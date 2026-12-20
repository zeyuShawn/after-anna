"""Local Archive Probe web app."""

import argparse
import json
import re
import ssl
import sqlite3
import unicodedata
from xml.etree import ElementTree
from concurrent.futures import ThreadPoolExecutor, wait
from contextlib import closing
from datetime import datetime, timezone
from functools import partial
from http import HTTPStatus
from http.client import HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from bs4 import BeautifulSoup
from sites import ENGLISH_SITE_NAMES, ENGLISH_SITE_ROLES, ENGLISH_STATE_LABELS, SITES, STATE_LABELS

ROOT = Path(__file__).resolve().parent
STATUS_URL = "https://aa.bence.gay/api/history?range=24h"
ATOM = "{http://www.w3.org/2005/Atom}"
WORKERS = 6
SEARCH_POOL = ThreadPoolExecutor(max_workers=10, thread_name_prefix="catalog")
BODY_LIMIT = 2_000_000
RESULT_LIMIT = 8
ISBN_PATTERN = re.compile(r"(?<![0-9])(?:97[89](?:[ -]?[0-9]){10}|[0-9](?:[ -]?[0-9]){8}[ -]?[0-9Xx])(?![0-9])")
STATIC = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "application/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}


class UpstreamError(Exception):
    def __init__(self, state):
        self.state = state


class SameHostRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        original = urlsplit(req.full_url)
        target = urlsplit(newurl)
        if not target.hostname or target.hostname.removeprefix("www.") != original.hostname.removeprefix("www.") or target.scheme != "https":
            raise UpstreamError("redirected")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def download(url, limit, timeout):
    request = Request(url, headers={"User-Agent": "AnnasRebirth/0.1 (+https://github.com/zeyuShawn/annas-rebirth)"})
    try:
        with build_opener(SameHostRedirect).open(request, timeout=timeout) as response:
            body = response.read(limit + 1)
            if len(body) > limit:
                raise UpstreamError("unexpected")
            return body, response.headers.get_content_charset() or "utf-8"
    except HTTPError as error:
        states = {401: "protected", 403: "protected", 404: "not_found", 429: "limited"}
        raise UpstreamError(states.get(error.code, "failed")) from error
    except (URLError, TimeoutError, OSError, HTTPException) as error:
        if isinstance(getattr(error, "reason", None), ssl.SSLCertVerificationError):
            raise UpstreamError("tls") from error
        timed_out = isinstance(error, TimeoutError) or isinstance(getattr(error, "reason", None), TimeoutError)
        raise UpstreamError("timeout" if timed_out else "failed") from error


def fetch(url):
    body, encoding = download(url, BODY_LIMIT, 7)
    return body.decode(encoding, errors="replace")


def read_json(body):
    try:
        parsed = json.loads(body)
    except json.JSONDecodeError as error:
        raise UpstreamError("unexpected") from error
    if not isinstance(parsed, dict):
        raise UpstreamError("unexpected")
    return parsed


def normalize(text):
    return "".join(c for c in unicodedata.normalize("NFKC", str(text)).casefold() if c.isalnum())


def isbn13(value):
    text = unicodedata.normalize("NFKC", str(value)).strip()
    text = re.sub(r"^ISBN(?:-1[03])?\s*[:：]?\s*", "", text, flags=re.I)
    code = re.sub(r"[ -]", "", text).upper()
    if re.fullmatch(r"[0-9]{9}[0-9X]", code):
        check = [int(x) for x in code[:9]] + [10 if code[-1] == "X" else int(code[-1])]
        if sum(n * (10 - i) for i, n in enumerate(check)) % 11:
            return None
        code = "978" + code[:9]
        return code + str((-sum(int(n) * (1 + 2 * (i % 2)) for i, n in enumerate(code))) % 10)
    if re.fullmatch(r"97[89][0-9]{10}", code):
        if sum(int(n) * (1 + 2 * (i % 2)) for i, n in enumerate(code)) % 10 == 0:
            return code
    return None


def book(title, author, url, source, endpoint, record_id, *, year=None, language=None,
         isbns=(), access="catalog", publisher=None, access_url=None):
    return {
        "title": str(title), "author": str(author or ""), "url": url, "source": source,
        "endpoint": endpoint, "record_id": str(record_id), "year": year, "language": language,
        "publisher": publisher, "isbns": sorted({code for value in isbns if (code := isbn13(value))}),
        "access": access, "access_url": access_url,
    }


def strings(value):
    if isinstance(value, list):
        return [item for item in value if isinstance(item, str)]
    return [value] if isinstance(value, str) else []


def public_url(value, hosts):
    if not isinstance(value, str):
        return None
    parts = urlsplit(value)
    if parts.scheme in ("https", "http") and parts.hostname in hosts and not parts.username:
        return urlunsplit(("https", parts.hostname, parts.path, parts.query, ""))
    return None


def parse_libgen(body, host):
    page = BeautifulSoup(body, "html.parser")
    empty = any(
        "curtab=f" in node.get("href", "") and node.get_text(" ", strip=True).casefold() == "files 0"
        for node in page.find_all("a", href=True)
    )
    hits = {}
    for row in page.find_all("tr"):
        cells = row.find_all("td", recursive=False)
        if len(cells) < 8:
            continue
        for anchor in cells[0].find_all("a", href=True):
            link = urlsplit(anchor["href"])
            edition = parse_qs(link.query).get("id", [""])[0]
            title = anchor.get_text(" ", strip=True)
            if link.path.rsplit("/", 1)[-1] != "edition.php" or not edition.isdecimal():
                continue
            if not title or ISBN_PATTERN.search(title) or not any(c.isalpha() for c in title):
                continue
            values = [cell.get_text(" ", strip=True) for cell in cells[:5]]
            hits.setdefault(edition, book(
                title, values[1], f"https://{host}/edition.php?id={edition}", "LibGen", host, edition,
                year=values[3], language=values[4], publisher=values[2],
                isbns=ISBN_PATTERN.findall(values[0]), access="record",
            ))
            break
    if hits:
        return list(hits.values())[:RESULT_LIMIT]
    if empty:
        return []
    heading = " ".join(node.get_text(" ", strip=True) for node in page.find_all(["title", "h1"])).casefold()
    if any(term in heading for term in ("captcha", "verify", "just a moment", "access denied", "log in")):
        raise UpstreamError("protected")
    raise UpstreamError("unexpected")


def libgen(host, query):
    url = f"https://{host}/index.php?" + urlencode({"req": query})
    return parse_libgen(fetch(url), host)


def open_library(query, code):
    if code:
        try:
            data = read_json(fetch(f"https://openlibrary.org/isbn/{code}.json"))
        except UpstreamError as error:
            if error.state == "not_found":
                return []
            raise
        key = str(data.get("key", ""))
        isbns = strings(data.get("isbn_13")) + strings(data.get("isbn_10"))
        if not re.fullmatch(r"/books/OL[0-9]+M", key) or not data.get("title"):
            raise UpstreamError("unexpected")
        if code not in {isbn13(value) for value in isbns}:
            raise UpstreamError("unexpected")
        access, reading_url = ol_read_access(key)
        return [book(
            data["title"], None, "https://openlibrary.org" + key, "Open Library", "openlibrary.org", key,
            year=data.get("publish_date"), publisher=", ".join(strings(data.get("publishers"))),
            isbns=isbns, access=access, access_url=reading_url,
        )]
    fields = ("key,title,author_name,first_publish_year,editions,editions.key,editions.title,"
              "editions.publish_date,editions.publisher,editions.ebook_access")
    args = {"q": query, "limit": RESULT_LIMIT, "fields": fields}
    data = read_json(fetch("https://openlibrary.org/search.json?" + urlencode(args)))
    if not isinstance(data.get("docs"), list):
        raise UpstreamError("unexpected")
    hits = []
    for row in data["docs"]:
        if not isinstance(row, dict):
            continue
        key = str(row.get("key", ""))
        if not re.fullmatch(r"/works/OL[0-9]+W", key) or not row.get("title"):
            continue
        author = ", ".join(strings(row.get("author_name")))
        editions = row.get("editions") or {}
        entries = editions.get("docs", []) if isinstance(editions, dict) else []
        edition = next((entry for entry in entries if isinstance(entry, dict) and
                        re.fullmatch(r"/books/OL[0-9]+M", str(entry.get("key", "")))), None)
        if edition:
            edition_key = edition["key"]
            access = {"public": "read", "borrowable": "borrow", "printdisabled": "restricted"}.get(
                edition.get("ebook_access"), "catalog",
            )
            hits.append(book(
                edition.get("title") or row["title"], author, "https://openlibrary.org" + edition_key,
                "Open Library", "openlibrary.org", edition_key,
                year=", ".join(strings(edition.get("publish_date"))),
                publisher=", ".join(strings(edition.get("publisher"))), access=access,
            ))
            continue
        hits.append(book(
            row["title"], author, "https://openlibrary.org" + key,
            "Open Library", "openlibrary.org", key, year=row.get("first_publish_year"),
        ))
    if data["docs"] and not hits:
        raise UpstreamError("unexpected")
    return hits


def ol_read_access(edition_key):
    edition_id = edition_key.rsplit("/", 1)[-1]
    try:
        data = read_json(fetch(f"https://openlibrary.org/api/volumes/brief/olid/{edition_id}.json"))
    except UpstreamError:
        return "catalog", None
    status = {"full access": "read", "borrow available": "borrow", "checked out": "checked_out"}
    matches = []
    for item in data.get("items") or []:
        if not isinstance(item, dict) or item.get("ol-edition-id") != edition_id:
            continue
        access = status.get(item.get("status"))
        link = public_url(item.get("itemURL"), {"openlibrary.org", "archive.org", "www.archive.org"})
        if access and link:
            matches.append((access, link))
    rank = {"read": 0, "borrow": 1, "checked_out": 2}
    return min(matches, key=lambda item: rank[item[0]]) if matches else ("catalog", None)


def gutenberg(query):
    params = urlencode({"query": query})
    try:
        body = fetch("https://www.gutenberg.org/ebooks/search.opds/?" + params)
        return parse_gutenberg_feed(body)
    except UpstreamError as official:
        try:
            return gutendex(query)
        except UpstreamError:
            raise official from None


def gutendex(query):
    data = read_json(fetch("https://gutendex.com/books/?" + urlencode({"search": query})))
    rows = data.get("results")
    if not isinstance(rows, list):
        raise UpstreamError("unexpected")
    hits = []
    for row in rows[:RESULT_LIMIT]:
        if not isinstance(row, dict) or not isinstance(row.get("id"), int) or not row.get("title"):
            continue
        authors = [author["name"] for author in row.get("authors") or []
                   if isinstance(author, dict) and isinstance(author.get("name"), str)]
        hits.append(gutenberg_book(row["id"], row["title"], ", ".join(authors), "gutendex.com"))
    if rows and not hits:
        raise UpstreamError("unexpected")
    return hits


def gutenberg_book(key, title, author, endpoint):
    return book(title, author, f"https://www.gutenberg.org/ebooks/{key}", "Project Gutenberg", endpoint,
                key, access="read")


def parse_gutenberg_feed(body):
    try:
        root = ElementTree.fromstring(body)
    except ElementTree.ParseError as error:
        raise UpstreamError("unexpected") from error
    if root.tag != ATOM + "feed":
        raise UpstreamError("unexpected")
    entries = root.findall(ATOM + "entry")
    hits = []
    for entry in entries:
        item_id = entry.findtext(ATOM + "id", "").strip()
        key = re.fullmatch(r"https?://(?:www\.)?gutenberg\.org/ebooks/(\d+)(?:\.opds)?", item_id)
        title = entry.findtext(ATOM + "title", "").strip()
        if key and title:
            author = entry.findtext(ATOM + "content", "").strip()
            hits.append(gutenberg_book(key[1], title, author, "gutenberg.org"))
    if entries and not hits:
        raise UpstreamError("unexpected")
    return hits[:RESULT_LIMIT]


def standard_ebooks(query):
    address = "https://standardebooks.org/ebooks?" + urlencode({"query": query})
    page = BeautifulSoup(fetch(address), "html.parser")
    if "browse ebooks" not in " ".join(heading.get_text(" ", strip=True).lower() for heading in page.select("h1")):
        raise UpstreamError("unexpected")
    hits = {}
    for anchor in page.select("main a[href]"):
        title = anchor.get_text(" ", strip=True)
        href = anchor["href"]
        path = urlsplit(href).path
        match = re.fullmatch(r"/ebooks/([a-z0-9-]+)/[a-z0-9-]+(?:/[a-z0-9-]+)?", path)
        if not title or not match or path in hits:
            continue
        listing = anchor.find_parent("li")
        if listing is None:
            continue
        author_path = f"/ebooks/{match[1]}"
        author = next((a.get_text(" ", strip=True) for a in listing.find_all("a", href=True)
                       if urlsplit(a["href"]).path == author_path), "")
        hits[path] = book(
            title, author, "https://standardebooks.org" + path, "Standard Ebooks",
            "standardebooks.org", path, access="read",
        )
    no_results = page.select_one("main input[name=query]") or re.search(
        r"no (?:matching |ebooks |books )?results|no ebooks|no matching|didn.t find",
        page.get_text(" ", strip=True), re.I,
    )
    if not hits and not no_results:
        raise UpstreamError("unexpected")
    return list(hits.values())[:RESULT_LIMIT]


def librivox(query):
    try:
        hits = librivox_catalog(query)
    except UpstreamError:
        return librivox_collection(query)
    return hits or librivox_collection(query)


def librivox_catalog(query):
    args = urlencode({"title": query, "format": "json", "limit": RESULT_LIMIT})
    data = read_json(fetch("https://librivox.org/api/feed/audiobooks/?" + args))
    rows = data.get("books")
    if rows is None and data.get("error"):
        raise UpstreamError("unexpected")
    if not isinstance(rows, list):
        raise UpstreamError("unexpected")
    hits = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("title"):
            continue
        link = public_url(row.get("url_librivox"), {"librivox.org", "www.librivox.org"})
        if not link:
            continue
        authors = [f'{author.get("first_name", "")} {author.get("last_name", "")}'.strip()
                   for author in row.get("authors") or [] if isinstance(author, dict)]
        hits.append(book(row["title"], ", ".join(filter(None, authors)), link, "LibriVox", "librivox.org",
                         row.get("id") or link, language=row.get("language"), access="listen"))
    if rows and not hits:
        raise UpstreamError("unexpected")
    return hits[:RESULT_LIMIT]


def librivox_collection(query):
    rows = archive_rows('collection:librivoxaudio AND title:"' + search_phrase(query) + '"')
    hits = []
    for row in rows:
        key = archive_id(row)
        if key:
            hits.append(book(
                row["title"], ", ".join(strings(row.get("creator"))), f"https://archive.org/details/{key}",
                "LibriVox", "archive.org · LibriVox 馆藏", key,
                language=", ".join(strings(row.get("language"))), access="listen",
            ))
    if rows and not hits:
        raise UpstreamError("unexpected")
    return hits


def search_phrase(query):
    return query.replace("\\", "\\\\").replace('"', '\\"')


def archive_id(row):
    if not isinstance(row, dict) or not row.get("title"):
        return None
    key = str(row.get("identifier", ""))
    return key if re.fullmatch(r"[A-Za-z0-9_.-]+", key) else None


def archive_rows(query):
    fields = ("identifier", "title", "creator", "date", "isbn", "access-restricted-item", "language")
    params = [("q", query), ("rows", RESULT_LIMIT), ("output", "json")] + [("fl[]", field) for field in fields]
    data = read_json(fetch("https://archive.org/advancedsearch.php?" + urlencode(params)))
    response = data.get("response")
    if not isinstance(response, dict) or not isinstance(response.get("docs"), list):
        raise UpstreamError("unexpected")
    return response["docs"][:RESULT_LIMIT]


def internet_archive(query, code):
    terms = f"isbn:{code}" if code else 'title:"' + search_phrase(query) + '"'
    rows = archive_rows(f"mediatype:texts AND {terms}")
    hits = []
    for row in rows:
        item_id = archive_id(row)
        if not item_id:
            continue
        flags = row.get("access-restricted-item")
        restricted = flags is True or "true" in strings(flags)
        hits.append(book(
            row["title"], ", ".join(strings(row.get("creator"))), f"https://archive.org/details/{item_id}",
            "Internet Archive", "archive.org", item_id, year=row.get("date"),
            isbns=strings(row.get("isbn")), access="restricted" if restricted else "catalog",
        ))
    if rows and not hits:
        raise UpstreamError("unexpected")
    return hits[:RESULT_LIMIT]


def observe(source, endpoint, loader):
    try:
        results = loader()
    except UpstreamError as error:
        return {"source": source, "endpoint": endpoint, "state": error.state,
                "checked_at": timestamp(), "count": 0}, []
    except (AttributeError, KeyError, TypeError, ValueError):
        return {"source": source, "endpoint": endpoint, "state": "unexpected",
                "checked_at": timestamp(), "count": 0}, []
    return {"source": source, "endpoint": endpoint, "state": "matched" if results else "empty",
            "checked_at": timestamp(), "count": len(results)}, results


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


def run_query(site, query, code=None):
    host = urlsplit(site.url).hostname
    handlers = {
        "libgen": partial(libgen, host, code or query),
        "open_library": partial(open_library, query, code),
        "internet_archive": partial(internet_archive, query, code),
        "gutenberg": partial(gutenberg, query),
        "standard": partial(standard_ebooks, query),
        "librivox": partial(librivox, query),
    }
    label = "LibGen" if site.adapter == "libgen" else site.name
    observation, entries = observe(label, host, handlers[site.adapter])
    if entries and site.adapter in ("gutenberg", "librivox"):
        observation["endpoint"] = entries[0]["endpoint"]
    return observation, entries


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


def render_status_table(original, observations, *, language="zh", summary=False):
    start, end = "<!-- SOURCE_STATUS:START -->", "<!-- SOURCE_STATUS:END -->"
    if original.count(start) != 1 or original.count(end) != 1 or original.index(start) > original.index(end):
        raise ValueError("状态快照标记缺失、重复或顺序有误。")
    before, tail = original.split(start, 1)
    _, after = tail.split(end, 1)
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
        return f"{before}{start}\n\n{time_note}\n\n{note}\n\n{end}{after}"
    headings = "| Source | Check | Observed status | Purpose |" if english else "| 来源 | 检测方式 | 实测状态 | 用途 |"
    lines = [
        time_note, "", headings, "| --- | --- | --- | --- |",
    ]
    for item in observations:
        method = methods[item["method"]]
        if item["method"] == "search" and item.get("endpoint") not in (None, urlsplit(item["url"]).hostname,
                                                                         urlsplit(item["url"]).hostname.removeprefix("www.")):
            endpoint = item["endpoint"]
            method += f" ({endpoint.replace('LibriVox 馆藏', 'LibriVox collection')})" if english else f"（{endpoint}）"
        state = labels[item["state"]]
        count = item["count"]
        if item["state"] == "matched":
            state += f" ({count} {'record' if count == 1 else 'records'})" if english else f"（{count} 条）"
        elif item["state"] == "data":
            state += f" ({count} {'point' if count == 1 else 'points'})" if english else f"（{count} 个观测点）"
        name = ENGLISH_SITE_NAMES.get(item["source"], item["source"]) if english else item["source"]
        role = ENGLISH_SITE_ROLES.get(item["role"], item["role"]) if english else item["role"]
        lines.append(f"| [{name}]({item['url']}) | {method} | {state} | {role} |")
    return before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after


def write_status_table(path, observations, *, language="zh"):
    updated = render_status_table(path.read_text(encoding="utf-8"), observations, language=language)
    path.write_text(updated, encoding="utf-8", newline="\n")


def author_key(name):
    return "".join(sorted(normalize(name) for name in re.split(r"[^\w]+", name) if name))


def group_hits(results, code, anchor):
    groups = {}
    for item in results:
        exact = code and code in item["isbns"]
        same_work = (
            anchor and normalize(item["title"]) == normalize(anchor["title"])
            and item["author"] and author_key(item["author"]) == author_key(anchor["author"])
        )
        title_key = normalize(item["title"])
        name_key = author_key(item["author"])
        if exact:
            key = ("isbn", code)
        elif title_key and name_key:
            key = ("work", title_key, name_key)
        else:
            key = (item["source"], item["record_id"])
        if key not in groups:
            groups[key] = {
                "title": item["title"], "author": item["author"], "isbn": code if exact else None,
                "kind": "exact" if exact else "work" if same_work else "candidate", "entries": [],
            }
        groups[key]["entries"].append(item)
    for group in groups.values():
        sources = {item["source"] for item in group["entries"]}
        if group["kind"] == "candidate" and len(sources) > 1:
            group["kind"] = "title_author"
    rank = {"exact": 0, "work": 1, "title_author": 2, "candidate": 3}
    return sorted(groups.values(), key=lambda group: rank[group["kind"]])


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
    parser.add_argument("--refresh-readme", action="store_true", help="检测公开来源并刷新中英文首页摘要与详细状态页")
    args = parser.parse_args()
    if args.refresh_readme:
        documents = (
            ("zh", ROOT / "README.md", True),
            ("en", ROOT / "README.en.md", True),
            ("zh", ROOT / "docs" / "source-status.md", False),
            ("en", ROOT / "docs" / "source-status.en.md", False),
        )
        originals = [(lang, path, summary, path.read_text(encoding="utf-8")) for lang, path, summary in documents]
        observations = check_sources()
        updates = [(path, render_status_table(original, observations, language=lang, summary=summary))
                   for lang, path, summary, original in originals]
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
