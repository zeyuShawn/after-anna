"""Fetch and parse upstream catalogs into source-independent book records."""

import json
import re
import ssl
from datetime import datetime, timezone
from functools import partial
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from xml.etree import ElementTree

from bs4 import BeautifulSoup

from catalog import book, isbn13, normalize


ATOM = "{http://www.w3.org/2005/Atom}"
BODY_LIMIT = 2_000_000
RESULT_LIMIT = 8
ISBN_PATTERN = re.compile(r"(?<![0-9])(?:97[89](?:[ -]?[0-9]){10}|[0-9](?:[ -]?[0-9]){8}[ -]?[0-9Xx])(?![0-9])")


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
