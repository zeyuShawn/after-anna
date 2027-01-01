"""Small, explicit public samples. Never use historic restricted library endpoints.
Validate identity/content rather than HTTP status. No samples are retained or published.
"""
import json
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
from adapters import UpstreamError, fetch, timestamp

SAMPLES = {
    "Project Gutenberg": ("sample", "https://www.gutenberg.org/cache/epub/84/pg84.txt", "Frankenstein · public-domain TXT"),
    "Wikisource": ("sample", "https://en.wikisource.org/wiki/The_Raven_and_Other_Poems/The_Raven", "The Raven · public-domain text"),
    "arXiv": ("sample", "https://arxiv.org/abs/1706.03762", "1706.03762 · abstract"),
    "Crossref": ("data", "https://api.crossref.org/works/10.1371/journal.pone.0000001", "DOI metadata"),
    "World Bank Open Data": ("data", "https://api.worldbank.org/v2/country/CHN/indicator/SP.POP.TOTL?format=json&per_page=1", "Population indicator"),
}


def valid_sample(name, body):
    if name == "Project Gutenberg":
        text = body.casefold()
        return "project gutenberg" in text and "frankenstein" in text and "mary wollstonecraft" in text and "shelley" in text and len(body) > 10000
    if name == "Wikisource":
        text = BeautifulSoup(body, "html.parser").get_text(" ", strip=True).casefold()
        return "once upon a midnight dreary" in text and "nevermore" in text
    if name == "arXiv":
        page = BeautifulSoup(body, "html.parser")
        title = page.find("meta", attrs={"name": "citation_title"})
        abstract = page.select_one("blockquote.abstract")
        return bool(title and "attention is all you need" in title.get("content", "").casefold() and abstract and len(abstract.get_text(strip=True)) > 100)
    try:
        obj = json.loads(body)
        if name == "Crossref":
            msg = obj["message"]
            return msg["DOI"].casefold() == "10.1371/journal.pone.0000001" and bool(msg["title"])
        if name == "World Bank Open Data":
            entry = obj[1][0]
            return entry["indicator"]["id"] == "SP.POP.TOTL" and entry["countryiso3code"] == "CHN" and isinstance(entry["value"], (int, float))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError):
        return False
    return False


def check_public_sample(name):
    method, url, label = SAMPLES[name]
    state = "unexpected"
    try:
        body = fetch(url)
        if valid_sample(name, body):
            state = "sample" if method == "sample" else "data"
    except UpstreamError as error:
        state = error.state
    return {"state": state, "endpoint": urlsplit(url).hostname, "sample_label": label, "checked_at": timestamp(),
            "count": int(state in {"sample", "data"})}
