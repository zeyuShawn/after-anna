"""Local Archive Probe web app."""

import argparse
import json
import re
import sqlite3
from concurrent.futures import ThreadPoolExecutor, wait
from contextlib import closing
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from bs4 import BeautifulSoup

from adapters import UpstreamError, fetch, read_json, run_query, timestamp
from catalog import group_hits, isbn13
from sites import ENGLISH_SITE_NAMES, ENGLISH_SITE_ROLES, ENGLISH_STATE_LABELS, SITES, STATE_LABELS

ROOT = Path(__file__).resolve().parent
STATUS_URL = "https://aa.bence.gay/api/history?range=24h"
WORKERS = 6
SEARCH_POOL = ThreadPoolExecutor(max_workers=10, thread_name_prefix="catalog")
STATIC = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "application/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}


def check_entrance(source, host, url=None):
    try:
        page = BeautifulSoup(fetch(url or f"https://{host}/"), "html.parser")
        heading = " ".join(tag.get_text(" ", strip=True) for tag in page.find_all(["title", "h1"])).casefold()
        state = "page" if heading else "unexpected"
        if any(term in heading for term in ("captcha", "verify", "just a moment", "access denied", "log in", "sign in")):
            state = "protected"
        sample = page.get_text(" ", strip=True)[:1000].casefold()
        if any(term in sample for term in ("the end of anna", "domain seized", "we are locked out of our servers")):
            state = "notice"
    except UpstreamError as error:
        state = error.state
    return {"source": source, "endpoint": host, "state": state, "checked_at": timestamp(), "count": 0}


def check_site(site):
    host = urlsplit(site.url).hostname
    if site.adapter == "swarm":
        method = "data"
        try:
            points = parse_swarm(fetch(STATUS_URL))
            result = {"state": "data", "endpoint": host, "checked_at": timestamp(), "count": len(points)}
        except UpstreamError as error:
            result = {"state": error.state, "endpoint": host, "checked_at": timestamp(), "count": 0}
    elif site.adapter:
        method = "search"
        result, _ = run_query(site, site.sample)
    else:
        method = "page"
        result = check_entrance(site.name, host, site.url)
    return {**result, "source": site.name, "url": site.url, "role": site.role,
            "method": method}


def check_sources():
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(check_site, SITES))


def query_batch(sites, query, code, seconds):
    tasks = [(site, SEARCH_POOL.submit(run_query, site, query, code)) for site in sites]
    done, pending = wait([task for _, task in tasks], timeout=seconds)
    for task in pending:
        task.cancel()
    results = []
    for site, task in tasks:
        if task in done:
            results.append(task.result())
        else:
            label = "LibGen" if site.adapter == "libgen" else site.name
            results.append(({"source": label, "endpoint": urlsplit(site.url).hostname,
                             "state": "timeout", "checked_at": timestamp(), "count": 0}, []))
    return results


def split_marked_block(text, kind):
    start, end = f"<!-- {kind}:START -->", f"<!-- {kind}:END -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        raise ValueError(f"{kind} 标记缺失、重复或顺序有误。")
    before, tail = text.split(start, 1)
    body, after = tail.split(end, 1)
    return before + start, body, end + after


def sync_community(root):
    updates = []
    for suffix in ("", ".en"):
        digest = root / "docs" / f"community-watch{suffix}.md"
        target = root / f"README{suffix}.md"
        _, excerpt, _ = split_marked_block(digest.read_text(encoding="utf-8"), "COMMUNITY_WATCH")
        if not excerpt.strip():
            raise ValueError(f"{digest.name} 的热帖摘要为空。")
        before, _, after = split_marked_block(target.read_text(encoding="utf-8"), "COMMUNITY_WATCH")
        updates.append((target, before + excerpt + after))
    for path, updated in updates:
        path.write_text(updated, encoding="utf-8", newline="\n")


def render_status_table(original, observations, *, language="zh", summary=False):
    before, _, after = split_marked_block(original, "SOURCE_STATUS")
    checked_at = max(result["checked_at"] for result in observations).replace("T", " ").replace("+00:00", " UTC")
    english = language == "en"
    methods = (
        {"search": "Sample search", "page": "Page response", "data": "Data API"}
        if english else {"search": "样例检索", "page": "页面响应", "data": "数据接口"}
    )
    labels = ENGLISH_STATE_LABELS if english else STATE_LABELS
    time_note = (
        f"Last checked {checked_at} from the network running the probe."
        if english else f"最近一次实测 {checked_at}。状态来自运行探测的网络。"
    )
    if summary:
        search_checks = [item for item in observations if item["method"] == "search"]
        matched = sum(item["state"] == "matched" for item in search_checks)
        search_count = len(search_checks)
        page_count = sum(item["method"] == "page" for item in observations)
        data_count = sum(item["method"] == "data" for item in observations)
        if english:
            search_note = (
                f"{matched}/{search_count} sample searches returned records"
                if search_count else "no sample searches"
            )
            page_label = "page check" if page_count == 1 else "page checks"
            data_label = "data API check" if data_count == 1 else "data API checks"
            note = f"{len(observations)} checks: {search_note}; {page_count} {page_label}, {data_count} {data_label}."
        else:
            search_note = f"{matched}/{search_count} 项样例检索返回书目" if search_count else "未做样例检索"
            note = f"共 {len(observations)} 项检测：{search_note}；另有 {page_count} 项页面检测、{data_count} 项数据接口检测。"
        return f"{before}\n\n{time_note}\n\n{note}\n\n{after}"
    headings = (
        "| Source | Connectivity | Check | Observed status | Purpose |"
        if english else "| 来源 | 连通性 | 检测方式 | 实测状态 | 用途 |"
    )
    legend = (
        "🟢 Endpoint responded · 🔴 Endpoint check failed · 🟡 Inconclusive. A notice page is a response, not proof the service works."
        if english else "🟢 端点有响应 · 🔴 端点检测失败 · 🟡 未能确认。公告页有响应，不代表原服务可用。"
    )
    lines = [
        time_note, "", legend, "", headings, "| --- | --- | --- | --- | --- |",
    ]
    for item in observations:
        method = methods[item["method"]]
        if item["method"] == "search" and item.get("endpoint") not in (None, urlsplit(item["url"]).hostname,
                                                                         urlsplit(item["url"]).hostname.removeprefix("www.")):
            endpoint = item["endpoint"]
            method += f" ({endpoint.replace('LibriVox 馆藏', 'LibriVox collection')})" if english else f"（{endpoint}）"
        state_key = item["state"]
        state = labels[state_key]
        if state_key in {"matched", "empty", "page", "notice", "data"}:
            connectivity = "🟢 Responded" if english else "🟢 有响应"
        elif state_key in {"failed", "timeout", "tls", "not_found"}:
            connectivity = "🔴 Failed" if english else "🔴 检测失败"
        else:
            connectivity = "🟡 Inconclusive" if english else "🟡 未确认"
        count = item["count"]
        if item["state"] == "matched":
            state += f" ({count} {'record' if count == 1 else 'records'})" if english else f"（{count} 条）"
        elif item["state"] == "data":
            state += f" ({count} {'point' if count == 1 else 'points'})" if english else f"（{count} 个观测点）"
        name = ENGLISH_SITE_NAMES.get(item["source"], item["source"]) if english else item["source"]
        role = ENGLISH_SITE_ROLES.get(item["role"], item["role"]) if english else item["role"]
        lines.append(f"| [{name}]({item['url']}) | {connectivity} | {method} | {state} | {role} |")
    return before + "\n\n" + "\n".join(lines) + "\n\n" + after


def write_status_table(path, observations, *, language="zh"):
    updated = render_status_table(path.read_text(encoding="utf-8"), observations, language=language)
    path.write_text(updated, encoding="utf-8", newline="\n")


def search(query):
    code = isbn13(query)
    isbn_adapters = {"libgen", "open_library", "internet_archive"}
    searchable = [site for site in SITES if site.adapter and site.adapter != "swarm"]
    primary = [site for site in searchable if not code or site.adapter in isbn_adapters]
    secondary = [site for site in searchable if code and site.adapter not in isbn_adapters]
    outcomes = query_batch(primary, query, code, seconds=15)
    matches = [item for _, entries in outcomes for item in entries if code and code in item["isbns"]]
    anchor = next((item for item in matches if item["author"]), matches[0] if matches else None)
    if code and anchor:
        title = re.sub(r"\s*\([^()]{1,45}\)\s*$", "", anchor["title"]).strip() or anchor["title"]
        outcomes.extend(query_batch(secondary, title, None, seconds=10))
    elif code:
        for site in secondary:
            outcomes.append(({"source": site.name, "endpoint": urlsplit(site.url).hostname,
                              "state": "skipped", "checked_at": None, "count": 0}, []))
    for index, (observation, entries) in enumerate(outcomes):
        if code:
            observation["exact_count"] = sum(code in item["isbns"] for item in entries)
            observation["title_fallback"] = index >= len(primary)
    results = [item for _, entries in outcomes for item in entries]
    return {"query": query, "groups": group_hits(results, code, anchor),
            "observations": [observation for observation, _ in outcomes]}


def parse_swarm(body):
    data = read_json(body)
    if not isinstance(data.get("points"), list):
        raise UpstreamError("unexpected")
    keys = ("healthy_count", "fragile_count", "dead_count")
    points = []
    for point in data["points"]:
        if not isinstance(point, dict):
            continue
        if not all(type(point.get(key)) is int and point[key] >= 0 for key in keys):
            continue
        try:
            time = datetime.fromisoformat(str(point.get("ts")).replace("Z", "+00:00"))
            if time.tzinfo is None:
                continue
        except ValueError:
            continue
        points.append({"ts": time.astimezone(timezone.utc).isoformat(), **{key: point[key] for key in keys}})
    if not points:
        raise UpstreamError("unexpected")
    return sorted(points, key=lambda point: point["ts"])[-96:]


def swarm_status(db_path):
    try:
        points = parse_swarm(fetch(STATUS_URL))
        state = "live"
    except UpstreamError as error:
        points = []
        state = error.state
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS status_snapshot (id INTEGER PRIMARY KEY, points TEXT NOT NULL, last_at TEXT NOT NULL)")
        if points:
            db.execute(
                "INSERT INTO status_snapshot VALUES (1, ?, ?) "
                "ON CONFLICT(id) DO UPDATE SET points=excluded.points, last_at=excluded.last_at "
                "WHERE excluded.last_at >= status_snapshot.last_at",
                (json.dumps(points), points[-1]["ts"]),
            )
        saved = db.execute("SELECT points, last_at FROM status_snapshot WHERE id=1").fetchone()
    if saved and (not points or saved[1] > points[-1]["ts"]):
        return {"points": json.loads(saved[0]), "state": "cached"}
    return {"points": points, "state": state}


class Handler(BaseHTTPRequestHandler):
    db_path = ROOT / ".archive-probe" / "status.db"

    def log_message(self, format, *args):
        return

    def send_body(self, status, content_type, data):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def send_json(self, status, data):
        self.send_body(status, "application/json; charset=utf-8", json.dumps(data, ensure_ascii=False).encode())

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path in STATIC:
            file_name, content_type = STATIC[url.path]
            self.send_body(HTTPStatus.OK, content_type, (ROOT / "static" / file_name).read_bytes())
        elif url.path == "/api/search":
            query = parse_qs(url.query).get("q", [""])[0].strip()
            if not query or len(query) > 160 or any(ord(c) < 32 for c in query):
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": "请输入 1 至 160 个字符的书名、作者或 ISBN。"})
            else:
                self.send_json(HTTPStatus.OK, search(query))
        elif url.path == "/api/swarm":
            self.send_json(HTTPStatus.OK, swarm_status(self.db_path))
        elif url.path == "/api/sources":
            self.send_json(HTTPStatus.OK, {"observations": check_sources()})
        else:
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "页面不存在。"})


def main():
    parser = argparse.ArgumentParser(description="启动 Anna’s Rebirth 本地查询")
    parser.add_argument("--port", type=int, default=8765)
    updates = parser.add_mutually_exclusive_group()
    updates.add_argument("--refresh-readme", action="store_true", help="检测公开来源并同步中英文首页与详情页的状态表")
    updates.add_argument("--sync-community", action="store_true", help="将社区观察的最新热帖摘要同步到中英文首页，不联网")
    args = parser.parse_args()
    if args.sync_community:
        sync_community(ROOT)
        return
    if args.refresh_readme:
        documents = (
            ("zh", ROOT / "README.md"),
            ("en", ROOT / "README.en.md"),
            ("zh", ROOT / "docs" / "source-status.md"),
            ("en", ROOT / "docs" / "source-status.en.md"),
        )
        originals = [(lang, path, path.read_text(encoding="utf-8")) for lang, path in documents]
        observations = check_sources()
        updates = [(path, render_status_table(original, observations, language=lang))
                   for lang, path, original in originals]
        for path, updated in updates:
            path.write_text(updated, encoding="utf-8", newline="\n")
        print(json.dumps(observations, ensure_ascii=False))
        return
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Anna's Rebirth http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
