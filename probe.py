"""after-anna: public knowledge source monitoring and bibliographic search."""

import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor, wait
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from bs4 import BeautifulSoup

from adapters import UpstreamError, fetch, run_query, timestamp
from public_samples import check_public_sample, SAMPLES
from catalog import group_hits, isbn13
from status_model import legacy_markdown_rows, service_icon, service_label, reachability, browser_evidence, FAILED
from sites import ENGLISH_SITE_NAMES, ENGLISH_SITE_ROLES, ENGLISH_STATE_LABELS, SITES, STATE_LABELS

ROOT = Path(__file__).resolve().parent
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
        # Require actual page content, not just a generic HTML title or a blank app shell.
        body = page.body or page
        for tag in body.find_all(["script", "style", "noscript", "template"]):
            tag.decompose()
        visible = body.get_text(" ", strip=True)
        has_body = len(visible) >= 60 or len(body.select("a[href]")) >= 2
        state = "page" if heading and has_body else "unexpected"
        if any(term in heading for term in ("captcha", "verify", "just a moment", "access denied", "log in", "sign in", "checking your browser")):
            state = "protected"
        sample = page.get_text(" ", strip=True)[:1000].casefold()
        if any(term in heading for term in ("domain for sale", "service unavailable", "site suspended", "maintenance mode", "bad gateway", "gateway timeout", "internal server error", "404 not found", "page not found", "website unavailable")):
            state = "failed"
        if any(term in sample for term in ("please enable javascript and cookies to continue", "verify you are human", "checking your browser before accessing", "request unsuccessful. incapsula incident id")):
            state = "protected"
        if any(term in sample for term in ("the end of anna", "domain seized", "we are locked out of our servers")):
            state = "notice"
    except UpstreamError as error:
        state = error.state
    return {"source": source, "endpoint": host, "state": state, "checked_at": timestamp(), "count": 0}


def check_entrance_repeated(source, host, url):
    result = check_entrance(source, host, url)
    result["attempts"] = 1
    if result["state"] in FAILED:
        retry = check_entrance(source, host, url)
        retry["attempts"] = 2 if retry["state"] in FAILED else 1
        result = retry
    return result


def check_site(site):
    host = urlsplit(site.url).hostname
    entrance = check_entrance_repeated(site.name, host, site.url)
    if site.name in SAMPLES:
        method = SAMPLES[site.name][0]
        result = check_public_sample(site.name)
    elif site.adapter:
        method = "search"
        result, _ = run_query(site, site.sample)
    else:
        method = "page"
        result = entrance
    row = {**result, "source": site.name, "url": site.url, "role": site.role,
           "method": method, "page_state": entrance["state"], "page_attempts": entrance["attempts"],
           "page_checked_at": entrance["checked_at"]}
    return row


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
            label = site.name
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


def render_status_table(original, observations, *, language="zh", summary=False, historical=None):
    before, _, after = split_marked_block(original, "SOURCE_STATUS")
    checked_at = max(max(result["checked_at"], result.get("browser_checked_at", "")) for result in observations).replace("T", " ").replace("+00:00", " UTC")
    english = language == "en"
    methods = (
        {"search": "Sample search", "page": "Page response", "data": "Data API", "sample": "Public sample content"}
        if english else {"search": "样例检索", "page": "页面响应", "data": "数据接口", "sample": "公开样例内容"}
    )
    labels = ENGLISH_STATE_LABELS if english else STATE_LABELS
    time_note = (
        f"Last checked {checked_at} from the test networks (probe and browser where noted; region unverified)."
        if english else f"最近一次实测 {checked_at}。状态来自自动探测及注明的浏览器复核网络（地区未核实）。"
    )
    if summary:
        search_checks = [item for item in observations if item["method"] == "search"]
        matched = sum(item["state"] == "matched" for item in search_checks)
        search_count = len(search_checks)
        page_count = sum(item["method"] == "page" for item in observations)
        data_count = sum(item["method"] == "data" for item in observations)
        sample_count = sum(item["method"] == "sample" for item in observations)
        if english:
            search_note = (
                f"{matched}/{search_count} sample searches returned records"
                if search_count else "no sample searches"
            )
            page_label = "page check" if page_count == 1 else "page checks"
            data_label = "data API check" if data_count == 1 else "data API checks"
            note = f"{len(observations)} checks: {search_note}; {page_count} {page_label}, {data_count} {data_label}, {sample_count} public content checks."
        else:
            search_note = f"{matched}/{search_count} 项样例检索返回书目" if search_count else "未做样例检索"
            note = f"共 {len(observations)} 项检测：{search_note}；另有 {page_count} 项页面检测、{data_count} 项数据接口检测、{sample_count} 项公开内容检测。"
        return f"{before}\n\n{time_note}\n\n{note}\n\n{after}"
    headings = (
        "| Source | Access status | Web connectivity | Check | Observed status | Purpose |"
        if english else "| 来源 | 访问状态 | 网页连通性 | 检测方式 | 实测状态 | 用途 |"
    )
    legend = (
        "🟢 Normal page opens · 🟡 Restricted or unconfirmed · 🔴 Page unavailable (shutdown notice or repeated failure) · ⚪ Not checked. Access checks do not certify search, download, or other features; any extra sample evidence is listed separately."
        if english else "🟢 正常网页可达 · 🟡 受限／待确认 · 🔴 网页异常（停服公告或多次失败） · ⚪ 未检测。只判断正常入口能否打开；检索、登录、下载不属于绿色判定条件，已有功能样例结果单独列示。"
    )
    lines = [
        time_note, "", legend, "", headings, "| --- | --- | --- | --- | --- | --- |",
    ]
    for item in observations:
        method = methods[item["method"]]
        if item["method"] == "search" and item.get("endpoint") not in (None, urlsplit(item["url"]).hostname,
                                                                         urlsplit(item["url"]).hostname.removeprefix("www.")):
            endpoint = item["endpoint"]
            method += f" ({endpoint.replace('LibriVox 馆藏', 'LibriVox collection')})" if english else f"（{endpoint}）"
        state_key = item["state"]
        state = labels[state_key]
        icon = service_icon(item)
        status = f"{icon} {service_label(icon, english)}"
        connectivity = reachability(item, english)
        if browser_evidence(item):
            method += " + browser retest" if english else "＋浏览器复核"
        if item.get("sample_label"):
            method += " — " + item["sample_label"] + " (" + item["endpoint"] + ")"
        if item.get("page_attempts", 1) > 1:
            connectivity += " (2 attempts)" if english else "（2 次探测）"
        count = item["count"]
        if item["state"] == "matched":
            state += f" ({count} {'record' if count == 1 else 'records'})" if english else f"（{count} 条）"
        elif item["state"] == "data":
            state += f" ({count} {'point' if count == 1 else 'points'})" if english else f"（{count} 个观测点）"
        if browser_evidence(item):
            state = ("Automatic: " if english else "自动：") + state
        state += " · " + item["checked_at"].replace("T", " ").replace("+00:00", " UTC")
        name = ENGLISH_SITE_NAMES.get(item["source"], item["source"]) if english else item["source"]
        role = ENGLISH_SITE_ROLES.get(item["role"], item["role"]) if english else item["role"]
        lines.append(f"| [{name}]({item['url']}) | {status} | {connectivity} | {method} | {state} | {role} |")
    if historical:
        count = len(historical.get("legacy", []))
        lines.extend(legacy_markdown_rows(historical, en=english))
        lines.extend(["", (
            f"**Scope:** {len(observations)} public resources and {count} historical/community observations. Historical names link to the observed page or data endpoint; these are monitoring references, not verified collection-access recommendations. Manual feedback is network- and date-specific."
            if english else f"**监测范围：** {len(observations)} 个公共资源与 {count} 项历史／社区观察。历史服务名称链接到原有观测页面或数据接口，不构成馆藏授权、全文可用或访问推荐。人工反馈仅代表报告网络及时间。"
        )])
    return before + "\n\n" + "\n".join(lines) + "\n\n" + after


def write_status_table(path, observations, *, language="zh"):
    updated = render_status_table(path.read_text(encoding="utf-8"), observations, language=language)
    path.write_text(updated, encoding="utf-8", newline="\n")


def search(query):
    code = isbn13(query)
    isbn_adapters = {"open_library", "internet_archive"}
    searchable = [site for site in SITES if site.adapter]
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


class Handler(BaseHTTPRequestHandler):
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
        elif url.path == "/api/sources":
            self.send_json(HTTPStatus.OK, {"observations": [{**r, "service_status": service_label(service_icon(r)), "service_icon": service_icon(r), "web_connectivity": reachability(r)} for r in check_sources()]})
        else:
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "页面不存在。"})


def main():
    parser = argparse.ArgumentParser(description="启动 after-anna 本地查询")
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
        hist_path = ROOT / "docs" / "historical-watch.json"
        historical = json.loads(hist_path.read_text(encoding="utf-8")) if hist_path.exists() else None
        updates = [(path, render_status_table(original, observations, language=lang, historical=historical))
                   for lang, path, original in originals]
        for path, updated in updates:
            path.write_text(updated, encoding="utf-8", newline="\n")
        (ROOT / "docs" / "source-status.json").write_text(
            json.dumps(observations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(json.dumps(observations, ensure_ascii=False))
        return
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"after-anna http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
