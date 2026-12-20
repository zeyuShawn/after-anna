from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import patch

import adapters
import catalog
import probe
from sites import Site


EDITION_HTML = """
<table><tr><td><a href="edition.php?id=101">A Sample History</a><br>
<a href="edition.php?id=101">0141439513; 9780141439518</a></td>
<td>Jane Example</td><td>Example Press</td><td>2005</td><td>English</td>
<td>100</td><td>2 MB</td><td>pdf</td><td></td></tr></table>
"""
EMPTY_HTML = '<html><a href="/index.php?req=missing&amp;curtab=f">Files 0</a></html>'
SWARM_JSON = """{"points":[{"ts":"2026-12-18T12:00:00Z","healthy_count":11,
"fragile_count":4,"dead_count":0},{"ts":"invalid","healthy_count":1,"fragile_count":2,"dead_count":3}]}"""
GUTENBERG_FEED = """<feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>https://www.gutenberg.org/ebooks/123.opds</id><title>A Sample History</title>
<content>Example, Jane</content></entry></feed>"""


class SourceTests(unittest.TestCase):
    def test_libgen_returns_the_edition_and_its_own_isbns(self):
        result, = adapters.parse_libgen(EDITION_HTML, "libgen.bz")
        self.assertEqual(result["record_id"], "101")
        self.assertEqual(result["title"], "A Sample History")
        self.assertEqual(result["isbns"], ["9780141439518"])
        self.assertEqual(result["endpoint"], "libgen.bz")

    def test_libgen_distinguishes_empty_and_protected(self):
        self.assertEqual(adapters.parse_libgen(EMPTY_HTML, "libgen.bz"), [])
        with self.assertRaises(adapters.UpstreamError) as protected:
            adapters.parse_libgen("<title>Verify you are human</title>", "libgen.bz")
        self.assertEqual(protected.exception.state, "protected")
        with self.assertRaises(adapters.UpstreamError) as unknown:
            adapters.parse_libgen("<title>Archive notice</title>", "libgen.bz")
        self.assertEqual(unknown.exception.state, "unexpected")

    def test_open_library_uses_exact_edition_record(self):
        body = """{"key":"/books/OL100M","title":"A Sample History","publish_date":"2005",
        "publishers":["Example Press"],"isbn_13":["9780141439518"]}"""
        with patch("adapters.fetch", side_effect=[body, '{"items":[]}']) as mock:
            result, = adapters.open_library("9780141439518", "9780141439518")
        self.assertEqual(result["url"], "https://openlibrary.org/books/OL100M")
        self.assertEqual(result["year"], "2005")
        self.assertEqual(mock.call_args_list[0].args, ("https://openlibrary.org/isbn/9780141439518.json",))

    def test_isbn13_checksum_and_conversion(self):
        self.assertEqual(catalog.isbn13("0-141-43951-3"), "9780141439518")
        self.assertEqual(catalog.isbn13("９７８０１４１４３９５１８"), "9780141439518")
        self.assertIsNone(catalog.isbn13("9780141439519"))

    def test_search_distinguishes_mirror_failure_and_same_work(self):
        def respond(url):
            if "libgen.bz" in url:
                return EDITION_HTML
            if "libgen.vg" in url:
                raise adapters.UpstreamError("timeout")
            if "archive.org/advancedsearch" in url:
                return '{"response":{"docs":[]}}'
            if "/api/volumes/brief/" in url:
                return '{"items":[]}'
            if "openlibrary.org" in url:
                return '{"key":"/books/OL100M","title":"A Sample History","isbn_13":["9780141439518"]}'
            if "gutenberg.org" in url:
                return GUTENBERG_FEED
            if "standardebooks.org" in url:
                return "<h1>Browse Ebooks</h1><p>No ebooks found</p>"
            if "librivox.org" in url:
                return '{"books":[]}'
            raise AssertionError(url)

        with patch("adapters.fetch", side_effect=respond):
            result = probe.search("9780141439518")
        exact, related = result["groups"]
        self.assertEqual((exact["kind"], related["kind"]), ("exact", "work"))
        self.assertEqual([item["source"] for item in exact["entries"]], ["LibGen", "Open Library"])
        by_host = {item["endpoint"]: item for item in result["observations"]}
        self.assertEqual(by_host["libgen.vg"]["state"], "timeout")
        self.assertEqual(by_host["openlibrary.org"]["exact_count"], 1)
        self.assertTrue(by_host["gutenberg.org"]["title_fallback"])

    def test_swarm_falls_back_to_previous_snapshot(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "status.db"
            with patch("probe.fetch", return_value=SWARM_JSON):
                first = probe.swarm_status(path)
            with patch("probe.fetch", side_effect=adapters.UpstreamError("timeout")):
                second = probe.swarm_status(path)
        self.assertEqual(first["state"], "live")
        self.assertEqual(second["state"], "cached")
        self.assertEqual(first["points"], second["points"])
        self.assertEqual(second["points"][0]["dead_count"], 0)

    def test_title_and_author_group_preserves_edition_evidence(self):
        row, = adapters.parse_libgen(EDITION_HTML, "libgen.bz")
        other = catalog.book("A Sample History", "Example, Jane", "https://www.gutenberg.org/ebooks/12",
                           "Project Gutenberg", "gutendex.com", 12, access="read")
        unrelated = {**row, "author": "Different Author", "record_id": "202"}
        matched, candidate = catalog.group_hits([row, other, unrelated], None, None)
        self.assertEqual(matched["kind"], "title_author")
        self.assertEqual(matched["entries"], [row, other])
        self.assertEqual(candidate["entries"], [unrelated])

    def test_homepage_response_does_not_claim_search_is_available(self):
        with patch("probe.fetch", return_value="<title>Sample catalog</title>"):
            observation = probe.check_entrance("Sample", "example.org")
        self.assertEqual(observation["state"], "page")
        self.assertEqual(observation["count"], 0)

    def test_open_library_access_is_specific_to_the_requested_edition(self):
        body = """{"items":[
          {"status":"full access","ol-edition-id":"OL808M","itemURL":"https://archive.org/details/other"},
          {"status":"borrow available","ol-edition-id":"OL100M","itemURL":"http://archive.org/details/example"}
        ]}"""
        with patch("adapters.fetch", return_value=body):
            self.assertEqual(adapters.ol_read_access("/books/OL100M"),
                             ("borrow", "https://archive.org/details/example"))

    def test_standard_ebooks_keeps_public_record_and_clean_empty_page(self):
        page = """<main><h1>Browse Ebooks</h1><ul><li>
        <a href="/ebooks/jane-example/sample-history">A Sample History</a>
        <a href="/ebooks/jane-example">Jane Example</a></li></ul></main>"""
        with patch("adapters.fetch", return_value=page):
            hit, = adapters.standard_ebooks("A Sample History")
        self.assertEqual(hit["author"], "Jane Example")
        self.assertEqual(hit["access"], "read")
        with patch("adapters.fetch", return_value="<main><h1>Browse Ebooks</h1><p>No ebooks found</p></main>"):
            self.assertEqual(adapters.standard_ebooks("missing"), [])

    def test_status_snapshot_updates_only_its_marked_section(self):
        sample = {"source": "Example", "url": "https://example.org/", "method": "page",
                  "role": "社区讨论", "state": "page", "checked_at": "2026-12-19T12:00:00+00:00", "count": 0}
        with TemporaryDirectory() as directory:
            path = Path(directory) / "README.md"
            english = Path(directory) / "README.en.md"
            template = "head\n<!-- SOURCE_STATUS:START -->\nold\n<!-- SOURCE_STATUS:END -->\nend"
            path.write_text(template, encoding="utf-8")
            english.write_text(template, encoding="utf-8")
            probe.write_status_table(path, [sample])
            probe.write_status_table(path, [sample])
            probe.write_status_table(english, [sample], language="en")
            actual = path.read_text(encoding="utf-8")
            translated = english.read_text(encoding="utf-8")
        self.assertTrue(actual.startswith("head\n"))
        self.assertTrue(actual.endswith("\nend"))
        self.assertEqual(actual.count("[Example](https://example.org/)"), 1)
        self.assertIn("2026-12-19 12:00:00 UTC", actual)
        self.assertIn("Last checked 2026-12-19 12:00:00 UTC", translated)
        self.assertIn("| Page response | Page reachable | Community discussion |", translated)

    def test_status_summary_uses_same_snapshot_as_detail_table(self):
        original = "Intro\n<!-- SOURCE_STATUS:START -->\nold\n<!-- SOURCE_STATUS:END -->\nTail\n"
        records = [
            {"checked_at": "2026-12-20T01:00:00+00:00", "method": "search", "state": "matched"},
            {"checked_at": "2026-12-20T01:01:00+00:00", "method": "search", "state": "empty"},
            {"checked_at": "2026-12-20T01:02:00+00:00", "method": "page", "state": "page"},
        ]
        for language, expected in (
            ("zh", "共 3 项检测：1/2 项样例检索返回书目；另有 1 项页面检测、0 项数据接口检测。"),
            ("en", "3 checks: 1/2 sample searches returned records; 1 page check, 0 data API checks."),
        ):
            with self.subTest(language=language):
                result = probe.render_status_table(original, records, language=language, summary=True)
                self.assertIn(expected, result)
                self.assertIn("2026-12-20 01:02:00 UTC", result)
                self.assertTrue(result.startswith("Intro\n<!-- SOURCE_STATUS:START -->"))
                self.assertTrue(result.endswith("<!-- SOURCE_STATUS:END -->\nTail\n"))
                self.assertNotIn("|", result)

    def test_status_summary_with_no_search_checks_omits_fraction(self):
        original = "<!-- SOURCE_STATUS:START -->\n<!-- SOURCE_STATUS:END -->"
        records = [{"checked_at": "2026-12-20T01:02:00+00:00", "method": "page", "state": "page"}]
        for language, expected in (("zh", "未做样例检索"), ("en", "no sample searches")):
            with self.subTest(language=language):
                result = probe.render_status_table(original, records, language=language, summary=True)
                self.assertIn(expected, result)
                self.assertNotIn("0/0", result)

    def test_librivox_can_use_its_internet_archive_collection(self):
        rows = [{"title": "A Sample History", "identifier": "sample_librivox", "creator": "Jane Example"}]
        with patch("adapters.librivox_catalog", side_effect=adapters.UpstreamError("not_found")), patch(
            "adapters.archive_rows", return_value=rows,
        ):
            record, = adapters.librivox("A Sample History")
        self.assertEqual(record["source"], "LibriVox")
        self.assertEqual(record["endpoint"], "archive.org · LibriVox 馆藏")
        self.assertEqual(record["access"], "listen")

    def test_query_budget_keeps_completed_sources(self):
        fast = Site("Fast", "https://example.org/", "test")
        slow = Site("Slow", "https://example.net/", "test")
        release = Event()

        def answer(site, query, code):
            if site == slow:
                release.wait(2)
            return {"source": site.name, "state": "matched"}, []

        try:
            with patch("probe.run_query", side_effect=answer):
                finished, pending = probe.query_batch([fast, slow], "sample", None, seconds=0.1)
        finally:
            release.set()
        self.assertEqual(finished[0]["state"], "matched")
        self.assertEqual(pending[0]["state"], "timeout")


if __name__ == "__main__":
    unittest.main()
