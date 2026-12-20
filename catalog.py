"""Source-independent book records, ISBN validation, and edition grouping."""

import re
import unicodedata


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
