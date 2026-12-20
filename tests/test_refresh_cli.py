"""Offline integration tests for refreshing the published status snapshot."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import probe


PAGES = ("README.md", "README.en.md", "docs/source-status.md", "docs/source-status.en.md")
START = "<!-- SOURCE_STATUS:START -->"
END = "<!-- SOURCE_STATUS:END -->"
FIXTURE = f"Keep this heading.\n\n{START}\n\nold snapshot\n\n{END}\n\nKeep this tail.\n"
SAMPLE = {
    "source": "Open Library",
    "url": "https://openlibrary.org/",
    "role": "书目",
    "method": "search",
    "state": "matched",
    "count": 1,
    "checked_at": "2026-12-20T01:02:00+00:00",
}


class RefreshCliTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for name in PAGES:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(FIXTURE, encoding="utf-8")

    def read(self, name):
        return (self.root / name).read_text(encoding="utf-8")

    def run_refresh(self):
        with (
            patch.object(probe, "ROOT", self.root),
            patch.object(probe, "check_sources", return_value=[SAMPLE]) as check,
            patch("sys.argv", ["probe.py", "--refresh-readme"]),
            redirect_stdout(StringIO()),
        ):
            probe.main()
            check.assert_called_once_with()

    def test_one_probe_refreshes_all_four_pages(self):
        self.run_refresh()
        for name in PAGES:
            with self.subTest(page=name):
                page = self.read(name)
                self.assertEqual(page.split(START)[0], FIXTURE.split(START)[0])
                self.assertEqual(page.split(END)[1], FIXTURE.split(END)[1])
                self.assertIn("2026-12-20 01:02:00 UTC", page)
                self.assertNotIn("old snapshot", page)
                if name.startswith("docs/"):
                    self.assertIn("| [Open Library]", page)
                else:
                    label = "1/1 sample searches" if ".en." in name else "1/1 项样例检索"
                    self.assertIn(label, page)
                    self.assertNotIn("| [Open Library]", page)

    def test_connectivity_is_separate_from_service_observation(self):
        observations = [
            {**SAMPLE, "method": "page", "state": state, "count": 0,
             "source": state, "url": "https://example.org/"}
            for state in ("notice", "empty", "protected", "timeout", "redirected")
        ]
        for lang, heading in (("zh", "连通性"), ("en", "Connectivity")):
            with self.subTest(lang=lang):
                page = probe.render_status_table(FIXTURE, observations, language=lang)
                self.assertIn(f"| {heading} |", page)
                for state, dot in (("notice", "🟢"), ("empty", "🟢"), ("protected", "🟡"),
                                   ("timeout", "🔴"), ("redirected", "🟡")):
                    self.assertIn(f"| [{state}](https://example.org/) | {dot}", page)
                self.assertIn("返回公告页" if lang == "zh" else "Notice page returned", page)

    def test_invalid_last_page_leaves_all_pages_untouched(self):
        invalid = PAGES[-1]
        (self.root / invalid).write_text(FIXTURE.replace(END, ""), encoding="utf-8")
        before = {name: self.read(name) for name in PAGES}
        with self.assertRaises(ValueError):
            self.run_refresh()
        self.assertEqual({name: self.read(name) for name in PAGES}, before)
