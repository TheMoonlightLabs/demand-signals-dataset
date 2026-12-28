import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).parent


class TestDemandSignalsDataset(unittest.TestCase):
    def test_signals_jsonl_schema(self):
        path = ROOT / "data" / "signals.jsonl"
        lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        self.assertGreaterEqual(len(lines), 4)
        required = {
            "id",
            "title",
            "platform",
            "community",
            "primary_url",
            "comment_count",
            "observed_pain",
            "incumbent_gap",
            "wedge_spec",
            "status",
        }
        ids = set()
        for ln in lines:
            rec = json.loads(ln)
            self.assertTrue(required.issubset(rec.keys()), f"Missing keys in {rec}")
            self.assertNotIn(rec["id"], ids)
            ids.add(rec["id"])
            self.assertTrue(rec["primary_url"].startswith("https://"))
            self.assertGreater(rec["comment_count"], 0)
            if rec.get("fixture"):
                fpath = ROOT / rec["fixture"]
                self.assertTrue(fpath.exists(), f"Missing fixture {rec['fixture']}")
                json.loads(fpath.read_text(encoding="utf-8"))

    def test_dual_audience_docs_non_empty(self):
        for name in ("README.md", "SKILL.md", "llms.txt", "index.html", "feed.xml", "schema/signal.schema.json"):
            p = ROOT / name
            self.assertTrue(p.exists(), f"Missing {name}")
            self.assertGreater(len(p.read_text(encoding="utf-8").strip()), 50)
        schema = json.loads((ROOT / "schema" / "signal.schema.json").read_text(encoding="utf-8"))
        self.assertIn("required", schema)


if __name__ == "__main__":
    unittest.main()
