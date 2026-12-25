"""Safety and evidence-boundary regression tests for the legacy and archive views."""
import json
from pathlib import Path
import unittest
import historical_watch as watch
from sites import ARCHIVES, SITES

class HistoricalWatchTests(unittest.TestCase):
    def test_zlibrary_manual_report_is_not_overwritten_by_probe_failure(self):
        data={"legacy":[{"source":"Z-Library","state":"failed","checked_at":"2026-12-25T17:00:00+00:00"}]}
        rendered=watch.render_legacy(data)
        self.assertIn("| Z-Library | 🟡 | 🔴",rendered)
        self.assertIn("🟢 人工反馈",rendered)
        self.assertIn("2026-12-26 01:05",rendered)
        self.assertNotIn("https://",rendered)
    def test_notice_is_not_service_recovery(self):
        data={"legacy":[{"source":"Anna’s Archive","state":"notice","checked_at":"2026-12-25T17:00:00+00:00"}]}
        self.assertIn("公告页不代表服务恢复",watch.render_legacy(data))
    def test_archive_metadata_and_monitoring_match(self):
        urls={s.url for s in SITES}
        self.assertGreaterEqual(len(ARCHIVES),21)
        for row in ARCHIVES:
            self.assertIn(row["url"],urls)
            self.assertTrue(row["url"].startswith("https://"))
            self.assertTrue(row["evidence"].startswith("https://"))
            self.assertTrue(row["fee"] and row["format"] and row["category"])
    def test_public_build_contains_legacy_and_catalog(self):
        p=Path(__file__).resolve().parents[1]
        catalog=json.loads((p/"docs/archive-catalog.json").read_text())
        html=(p/"docs/index.html").read_text()
        for row in catalog:
            self.assertIn(row["url"],html)
        self.assertIn('id="category"',html)
        self.assertIn('id="fee"',html)
        self.assertIn('id="legacy"',html)
        self.assertIn('id="save"',html)
        self.assertEqual(html.count('<article class="source"'),len(SITES))

if __name__ == "__main__":
    unittest.main()
