"""Safety and evidence-boundary regressions for unified status and catalog."""
import json
from pathlib import Path
import unittest
from bs4 import BeautifulSoup
from sites import ARCHIVES, SITES
from status_model import legacy_rows, legacy_markdown_rows, observation_id, LEGACY_META
from legacy_sources import LEGACY_ENDPOINTS
import historical_watch as watch
from probe import split_marked_block

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT/"docs"

class HistoricalWatchTests(unittest.TestCase):
    def test_zlibrary_manual_report_is_not_overwritten_by_probe_failure(self):
        data={"legacy":[{"source":"Z-Library","state":"failed","checked_at":"2026-12-25T17:00:00+00:00"}],"manual":watch.MANUAL}
        row=legacy_rows(data)[0]
        self.assertEqual(row["icon"],"🟡")
        self.assertIn("连接失败",row["result"])
        self.assertIn("🟢 人工反馈",row["result"])
        self.assertIn("2026-12-26 01:05",row["result"])
        self.assertTrue(row["external"])
        self.assertEqual(row["url"],LEGACY_ENDPOINTS["Z-Library"])
        md=legacy_markdown_rows(data)[0]
        self.assertEqual(len(md.strip("|").split("|")),6)
        self.assertIn(LEGACY_ENDPOINTS["Z-Library"],md)

    def test_notice_is_not_service_recovery(self):
        data={"legacy":[{"source":"Anna’s Archive","state":"notice","checked_at":"2026-12-25T17:00:00+00:00"}]}
        self.assertIn("未验证服务恢复",legacy_rows(data)[0]["result"])
        self.assertEqual(legacy_rows(data)[0]["icon"],"🔴")
        self.assertEqual(legacy_rows(data)[0]["reachability"],"网页有响应")

    def test_all_legacy_rows_have_specific_classification_and_description(self):
        history=json.loads((DOCS/"historical-watch.json").read_text())
        self.assertEqual(set(LEGACY_META), {x["source"] for x in history["legacy"]})
        self.assertEqual(set(LEGACY_ENDPOINTS),set(LEGACY_META))
        zh=legacy_rows(history)
        en=legacy_rows(history,en=True)
        for r,eng in zip(zh,en):
            self.assertIn(r["group"], ("books","monitoring","community"))
            self.assertTrue(r["tag"] and r["purpose"] and eng["purpose"])
            self.assertNotIn("历史可用性观测",r["purpose"])
            self.assertNotEqual(r["purpose"],eng["purpose"])
        for name in ("status","offline"):
            soup=BeautifulSoup((DOCS/(name+".html")).read_text(),"html.parser")
            for r in zh:
                row=soup.find(id=r["anchor"])
                self.assertEqual(row["data-category"],r["group"])
                self.assertEqual(row.select("td")[-1].get_text(),r["purpose"])
                self.assertIn("北京时间",row.select("td")[4].select_one("small").get_text())
            opts={o["value"] for o in soup.select("#status-category option")}
            self.assertTrue({"books","monitoring","community"} <= opts)

    def test_archive_metadata_and_monitoring_match(self):
        urls={s.url for s in SITES}
        self.assertGreaterEqual(len(ARCHIVES),21)
        for row in ARCHIVES:
            self.assertIn(row["url"],urls)
            self.assertTrue(row["url"].startswith("https://"))
            self.assertTrue(row["evidence"].startswith("https://"))
            self.assertTrue(row["fee"] and row["format"] and row["category"])

    def test_public_build_contains_unified_status_and_catalog(self):
        status=BeautifulSoup((DOCS/"status.html").read_text(),"html.parser")
        catalog=BeautifulSoup((DOCS/"catalog.html").read_text(),"html.parser")
        history=json.loads((DOCS/"historical-watch.json").read_text())["legacy"]
        rows=status.select("#status-rows tr")
        self.assertEqual(len(rows),len(SITES)+len(history))
        self.assertTrue(all(len(row.select("td"))==6 for row in rows))
        self.assertTrue(all(row.select_one("td a[href]") for row in rows))
        self.assertEqual(len(status.select("#status-rows tr[data-kind=public]")),len(SITES))
        self.assertEqual(len(catalog.select("article.source[data-kind=public]")),len(SITES))
        self.assertEqual(len(catalog.select("article.source[data-kind=history]")),len(history))
        self.assertEqual(len(catalog.select("article.source")),len(SITES)+len(history))
        for entry in ARCHIVES:
            self.assertIn(entry["url"],str(catalog))
        for row in history:
            name=row["source"]
            anchor=observation_id(name)
            url=LEGACY_ENDPOINTS[name]
            elem=status.find(id=anchor)
            link=elem.select_one("td a")
            self.assertEqual(link["href"],url)
            self.assertEqual(link["target"],"_blank")
            self.assertIn("noopener",link["rel"])
            card=catalog.find(id="catalog-"+anchor)
            self.assertEqual(card["data-kind"],"history")
            self.assertEqual(card["data-fee"],"未核实")
            self.assertTrue(card["data-category"].startswith("history-"))
            self.assertEqual(card.select_one("h3 a")["href"],url)
            self.assertEqual(card.select_one(".card-bottom a")["href"],"status.html#"+anchor)
            self.assertIn("授权未核实",card.get_text())
        self.assertIsNotNone(catalog.select_one("#category option[value=history-all]"))
        self.assertIsNotNone(catalog.select_one("#category"))
        self.assertIsNotNone(catalog.select_one("#fee"))
        self.assertNotIn("id=\"legacy\"",str(status))
        for suffix in ("",".en"):
            readme=(ROOT/f"README{suffix}.md").read_text()
            detail=(DOCS/f"source-status{suffix}.md").read_text()
            self.assertEqual(split_marked_block(readme,"SOURCE_STATUS")[1],split_marked_block(detail,"SOURCE_STATUS")[1])
            self.assertNotIn("LEGACY_WATCH",readme)
            self.assertEqual(sum(line.startswith("| [") for line in split_marked_block(readme,"SOURCE_STATUS")[1].splitlines()),len(SITES)+len(history))

if __name__ == "__main__":
    unittest.main()
