import unittest
from unittest.mock import patch
from status_model import service_icon, reachability, legacy_rows
from public_samples import valid_sample, check_public_sample
from probe import check_entrance_repeated, check_entrance, check_site, render_status_table
from sites import SITES

class ServiceStatusTests(unittest.TestCase):
    def test_normal_page_can_be_green_without_feature_probe(self):
        self.assertEqual(service_icon({"state":"page"}),"🟢")
        self.assertEqual(service_icon({"state":"notice"}),"🔴")
        self.assertEqual(reachability({"state":"notice"}),"网页有响应")
        self.assertEqual(service_icon({"state":"skipped"}),"⚪")
        self.assertEqual(service_icon({"state":"failed","attempts":1}),"🟡")
        self.assertEqual(service_icon({"state":"failed","attempts":2}),"🔴")
    def test_page_status_is_independent_of_function_result(self):
        for state in ("matched","data","sample"):
            self.assertEqual(service_icon({"state":state,"page_state":"page"}),"🟢")
            self.assertEqual(service_icon({"state":state,"page_state":"protected"}),"🟡")
            self.assertEqual(service_icon({"state":state}),"🟡")
        self.assertEqual(service_icon({"state":"empty","page_state":"page"}),"🟢")
        self.assertEqual(service_icon({"state":"failed","page_state":"page"}),"🟢")
        self.assertEqual(service_icon({"state":"sample","page_state":"failed","page_attempts":2}),"🔴")
    def test_title_only_and_error_page_are_not_normal(self):
        for html, expected in [
            ("<title>Empty catalog</title>", "unexpected"),
            ("<title>Bad gateway</title><p>Server error</p>", "failed"),
            ("<title>Catalog</title><p>Verify you are human</p>", "protected"),
            ("<title>Library</title><body><a href='/search'>Search</a><a href='/about'>About</a></body>", "page"),
        ]:
            with self.subTest(html=html), patch("probe.fetch", return_value=html):
                self.assertEqual(check_entrance("Example","example.org")["state"], expected)
    def test_browser_retest_is_current_and_does_not_override_notice(self):
        r = {"state":"unexpected","page_state":"unexpected","checked_at":"2027-01-01T12:38:00+00:00","browser_state":"page","browser_checked_at":"2027-01-01T12:41:00+00:00"}
        self.assertEqual(service_icon(r),"🟢")
        self.assertIn("浏览器正常打开",reachability(r))
        self.assertEqual(service_icon({**r,"browser_checked_at":"2026-12-31T12:41:00+00:00"}),"🟡")
        self.assertEqual(service_icon({**r,"page_state":"notice"}),"🔴")
        self.assertEqual(service_icon({**r,"browser_state":"protected"}),"🟡")
    def test_retry_requires_two_failures(self):
        with patch("probe.check_entrance",side_effect=[{"state":"timeout"},{"state":"page"}]):
            self.assertEqual(check_entrance_repeated("test","example.org","https://example.org/")["attempts"],1)
        with patch("probe.check_entrance",side_effect=[{"state":"timeout"},{"state":"failed"}]):
            self.assertEqual(check_entrance_repeated("test","example.org","https://example.org/")["attempts"],2)
    def test_samples_reject_error_or_placeholder_html(self):
        for name in ("Project Gutenberg","Wikisource","arXiv","Crossref","World Bank Open Data"):
            self.assertFalse(valid_sample(name,"<html><title>Access denied</title></html>"))
        self.assertTrue(valid_sample("Project Gutenberg","Project Gutenberg Frankenstein Mary Wollstonecraft (Godwin) Shelley "+"x"*11000))
        self.assertTrue(valid_sample("Wikisource","<p>Once upon a midnight dreary</p><p>Nevermore</p>"))
        self.assertTrue(valid_sample("Crossref",'{"message":{"DOI":"10.1371/journal.pone.0000001","title":["Example"]}}'))
        self.assertFalse(valid_sample("Crossref",'{"message":{"DOI":"10.1371/journal.pone.9999999","title":["Example"]}}'))
        self.assertTrue(valid_sample("World Bank Open Data",'[{},[{"indicator":{"id":"SP.POP.TOTL"},"countryiso3code":"CHN","value":123}]]'))
    def test_notice_can_be_reachable_without_green(self):
        with patch("probe.fetch",return_value="<title>Archive</title><p>The End of Anna</p>"):
            row=check_entrance("Anna","example.org")
        self.assertEqual(row["state"],"notice")
        self.assertEqual(service_icon(row),"🔴")
    def test_public_sample_status_does_not_confuse_content_with_entire_archive(self):
        site=next(x for x in SITES if x.name=="Project Gutenberg")
        with patch("probe.check_entrance_repeated",return_value={"state":"protected","attempts":1,"checked_at":"2027-01-01T00:00:00+00:00"}),patch("probe.check_public_sample",return_value={"state":"sample","count":1,"checked_at":"2027-01-01T00:00:00+00:00","sample_label":"Example"}):
            row=check_site(site)
        self.assertEqual(service_icon(row),"🟡")
        self.assertEqual(reachability(row),"受限／跳转")

    def test_published_views_share_exact_status_policy(self):
        import json
        from pathlib import Path
        from bs4 import BeautifulSoup
        from status_model import legacy_rows
        root=Path(__file__).resolve().parents[1]
        public=json.loads((root/"docs/source-status.json").read_text())
        historical=json.loads((root/"docs/historical-watch.json").read_text())
        mapping={"🟢":"green","🟡":"amber","🔴":"red","⚪":"gray"}
        expected=[(r["source"],service_icon(r)) for r in public]+[(r["name"],r["icon"]) for r in legacy_rows(historical)]
        for filename in ("status.html","offline.html"):
            soup=BeautifulSoup((root/"docs"/filename).read_text(),"html.parser")
            rows=soup.select("#status-rows tr")
            self.assertEqual(len(rows),len(expected))
            for row,(name,icon) in zip(rows,expected):
                self.assertIn(name,row.select_one("td").get_text())
                self.assertEqual(row["data-status"],mapping[icon])
        for filename in ("README.md","README.en.md"):
            block=(root/filename).read_text().split("<!-- SOURCE_STATUS:START -->")[1].split("<!-- SOURCE_STATUS:END -->")[0]
            rows=[r for r in block.splitlines() if r.startswith("| [")]
            self.assertEqual(len(rows),len(expected))
            for row,(_,icon) in zip(rows,expected):
                self.assertTrue(row.split("|")[2].strip().startswith(icon))
