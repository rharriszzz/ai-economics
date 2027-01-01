"""Reconcile the worked examples and the offline edition's bundled data."""
import base64
import json
from pathlib import Path
import re
import unittest

from analysis import Campus, annual_charge, growth_needed, saving_per_case

ROOT = Path(__file__).resolve().parent


class ArticleTests(unittest.TestCase):
    def test_quarterly_costs(self):
        self.assertEqual(11555-5558-5023, 974)
        self.assertEqual(16956-9863-7660, -567)
        self.assertEqual(round((9863-5558)/(16956-11555),2), .80)

    def test_growth(self):
        for sales, expenses, percentages in [(16956,17523,[1.7,32.2,62.7]),
                                              (10000,20900,[44.6,87.9,131.3])]:
            for annual, expected in zip((0,.30,.60), percentages):
                growth = growth_needed(sales, expenses, annual)
                self.assertAlmostEqual(sales*(1+growth)**2, expenses*(1+annual)**2)
                self.assertEqual(round(growth*100,1),expected)

    def test_case_savings(self):
        value = saving_per_case()
        self.assertAlmostEqual(value, 4-40/11.5)
        self.assertEqual(round(value-.30,2),.22)
        self.assertEqual(round(value*.5-.30,2),-.04)

    def test_charge(self):
        self.assertEqual(annual_charge(100,0,5),20)
        for years in (3,5,15):
            cost = annual_charge(1,.10,years)
            self.assertAlmostEqual(sum(cost/1.10**t for t in range(1,years+1)),1.)

    def test_site(self):
        data = Campus().costs()
        self.assertEqual(data["capital"],3_630_000_000)
        self.assertAlmostEqual(data["kwh"],1_007_400_000,places=5)
        self.assertEqual(round(data["annual"]/1e6,1),898.6)
        self.assertEqual(round(data["annual"]/1.2e9,3),.749)
        for site, price in [(Campus(),936), (Campus(price_kwh=0),863),
                            (Campus(price_kwh=.14),1009), (Campus(utilization=.6),1248),
                            (Campus(equipment_years=3),1296)]:
            self.assertEqual(round(site.costs()["price_kw_month"]),price)
        for params in ({"pue":.8},{"it_mw":0},{"utilization":0},{"equipment_years":0}):
            with self.assertRaises(ValueError):
                Campus(**params)

    def test_interactive_edition(self):
        text = (ROOT/"ai-economics.html").read_text(encoding="utf-8")
        self.assertEqual(text.count("<section "),6)
        embedded = json.loads(re.search(r"const capital = (.+);",text)[1])
        for year in range(2,9):
            self.assertEqual(embedded[str(year)], Campus(equipment_years=year,price_kwh=0).costs()["annual"])
        for name, data in re.findall('download="([^"]+)" href="data:text/plain;base64,([^"]+)"',text):
            self.assertEqual(base64.b64decode(data), (ROOT/name).read_bytes())
        bibliography = (ROOT/"references.bib").read_text(encoding="utf-8")
        urls = set(re.findall(r"url = \{([^}]+)\}",bibliography))
        self.assertEqual(len(urls),26)
        self.assertIn('https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html', urls)
        self.assertIn('Revised 31 December 2026', text)
        article = text.split("<main>")[1].split("</main>")[0]
        self.assertEqual(urls,{url.split("#")[0] for url in re.findall(r'href="(https:[^"]+)"',article)})
        self.assertNotIn("file://",text)

    def test_figure_and_deployment(self):
        from figure import chart
        from xml.etree import ElementTree
        ElementTree.fromstring(chart())
        self.assertEqual(chart(), (ROOT/"costs.svg").read_text(encoding="utf-8"))
        dist = ROOT / "dist"
        assets = {"ai-economics.pdf", "analysis.py", "references.bib", "costs.svg"}
        self.assertEqual({p.name for p in dist.iterdir()}, assets | {"index.html"})
        for asset in assets:
            self.assertEqual((dist/asset).read_bytes(), (ROOT/asset).read_bytes())
        self.assertEqual((dist/"index.html").read_bytes(), (ROOT/"ai-economics.html").read_bytes())
        self.assertIn('href="ai-economics.pdf"', (dist/"index.html").read_text(encoding="utf-8"))
