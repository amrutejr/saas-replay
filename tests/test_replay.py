import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "saas-replay"
EXAMPLE = ROOT / "examples" / "agency.json"
sys.path.insert(0, str(SKILL / "scripts"))
from forecast import forecast


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.base = json.loads(EXAMPLE.read_text())["base"]

    def test_report(self):
        output = subprocess.check_output(
            [sys.executable, SKILL / "scripts" / "forecast.py", EXAMPLE]
        )
        cases = json.loads(output)
        for name, first, last, sales in [
            ("downside", 0, 0, 0),
            ("base", 98, 393.80, 3101.74),
            ("upside", 196, 884.21, 6690.50),
        ]:
            rows = cases[name]
            self.assertEqual(len(rows), 12)
            self.assertEqual(rows[0]["mrr"], first)
            self.assertEqual(rows[-1]["mrr"], last)
            self.assertEqual(rows[-1]["cumulative_sales"], sales)

    def test_churn_and_delay(self):
        self.assertEqual(forecast(self.base)[1]["active"], 2.7)
        self.base["channels"].pop()
        self.assertAlmostEqual(forecast(self.base)[-1]["mrr"], 98 * .95**11, places=2)

    def test_capacity(self):
        self.assertEqual(forecast(dict(self.base, capacity=1))[-1]["cumulative_sales"], 588)

    def test_invalid_inputs(self):
        for changes in ({"churn": 1.1}, {"market": 499}, {"price": -2}, {"price": True}):
            with self.assertRaises(ValueError):
                forecast(dict(self.base, **changes))
        for changes in ({"reach": [1]}, {"lag": -1}, {"conversion": 2}):
            with self.assertRaises(ValueError):
                forecast(dict(self.base, channels=[dict(self.base["channels"][0], **changes)]))

    def test_package(self):
        doc = (SKILL / "SKILL.md").read_text()
        self.assertTrue(doc.startswith("---\nname: saas-replay\ndescription: "))
        self.assertLess(len(doc.splitlines()), 500)
        ET.parse(ROOT / "assets" / "banner.svg")
        for path in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((path.parent / link).is_file(), (path, link))

    def test_weighted_scores(self):
        report = (ROOT / "examples" / "agency.md").read_text()
        rows = re.findall(r"\| ([1-5](?:/[1-5]){4}) \| (\d+) \|", report)
        self.assertEqual(len(rows), 3)
        for scores, total in rows:
            points = zip(map(int, scores.split("/")), [30, 25, 15, 15, 15])
            self.assertEqual(sum(score * weight for score, weight in points), int(total) * 5)
