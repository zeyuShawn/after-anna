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
        import json
        self.assertEqual(json.loads((self.root / "docs/source-status.json").read_text()), [SAMPLE])
        for name in PAGES:
            with self.subTest(page=name):
                page = self.read(name)
                self.assertEqual(page.split(START)[0], FIXTURE.split(START)[0])
                self.assertEqual(page.split(END)[1], FIXTURE.split(END)[1])
                self.assertIn("2026-12-20 01:02:00 UTC", page)
                self.assertNotIn("old snapshot", page)
                self.assertIn("| [Open Library]", page)
        for home, detail in zip(PAGES[:2], PAGES[2:]):
            block = lambda page: page.split(START)[1].split(END)[0]
            self.assertEqual(block(self.read(home)), block(self.read(detail)))

    def test_community_sync_copies_only_current_edition_and_does_not_probe(self):
        start, end = "<!-- COMMUNITY_WATCH:START -->", "<!-- COMMUNITY_WATCH:END -->"
        for suffix, headline in (("", "社区新帖"), (".en", "New thread")):
            fixture = self.root / "docs" / f"community-watch{suffix}.md"
            fixture.write_text(f"Private to the detail page.\n{start}\n\n{headline}\n\n{end}\nOlder coverage.\n", encoding="utf-8")
            target = self.root / f"README{suffix}.md"
            target.write_text(f"Intro\n{start}\nold headline\n{end}\n{FIXTURE}", encoding="utf-8")
        with (
            patch.object(probe, "ROOT", self.root),
            patch.object(probe, "check_sources") as check,
            patch("sys.argv", ["probe.py", "--sync-community"]),
        ):
            probe.main()
            check.assert_not_called()
        for suffix, headline in (("", "社区新帖"), (".en", "New thread")):
            self.assertEqual(self.read(f"README{suffix}.md"),
                             f"Intro\n{start}\n\n{headline}\n\n{end}\n{FIXTURE}")

    def test_community_sync_rejects_broken_second_digest_before_writing(self):
        start, end = "<!-- COMMUNITY_WATCH:START -->", "<!-- COMMUNITY_WATCH:END -->"
        paths = [self.root / f"README{suffix}.md" for suffix in ("", ".en")]
        original = f"{start}\nold headline\n{end}\n"
        for path in paths:
            path.write_text(original, encoding="utf-8")
        (self.root / "docs/community-watch.md").write_text(f"{start}\nnew headline\n{end}\n", encoding="utf-8")
        (self.root / "docs/community-watch.en.md").write_text(start, encoding="utf-8")
        with self.assertRaises(ValueError):
            probe.sync_community(self.root)
        self.assertEqual([p.read_text(encoding="utf-8") for p in paths], [original, original])

    def test_connectivity_is_separate_from_service_observation(self):
        observations = [
            {**SAMPLE, "method": "page", "state": state, "count": 0,
             "source": state, "url": "https://example.org/"}
            for state in ("notice", "empty", "protected", "timeout", "redirected")
        ]
        for lang, heading in (("zh", "网页连通性"), ("en", "Web connectivity")):
            with self.subTest(lang=lang):
                page = probe.render_status_table(FIXTURE, observations, language=lang)
                self.assertIn(f"| {heading} |", page)
                for state, dot in (("notice", "🔴"), ("empty", "🟡"), ("protected", "🟡"),
                                   ("timeout", "🟡"), ("redirected", "🟡")):
                    self.assertIn(f"| [{state}](https://example.org/) | {dot}", page)
                self.assertIn("返回公告页" if lang == "zh" else "Notice page returned", page)

    def test_invalid_last_page_leaves_all_pages_untouched(self):
        invalid = PAGES[-1]
        (self.root / invalid).write_text(FIXTURE.replace(END, ""), encoding="utf-8")
        before = {name: self.read(name) for name in PAGES}
        with self.assertRaises(ValueError):
            self.run_refresh()
        self.assertEqual({name: self.read(name) for name in PAGES}, before)
