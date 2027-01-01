"""Reconcile the worked examples and the offline edition's bundled data."""
import base64
import json
from pathlib import Path
import re
import unittest

from analysis import A100_EUR, Campus, annual_charge, billing_mw, growth_needed, saving_per_case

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
        self.assertAlmostEqual(.30/value, .575)
        self.assertAlmostEqual(567/5000, .1134)
        self.assertEqual(round(100*3.19/7.69, 1), 41.5)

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

    def test_sell_or_relet(self):
        self.assertEqual((A100_EUR[3], A100_EUR[6], sum(A100_EUR)), (8750, 4600, 52900))
        site = Campus()
        r = site.renewal()
        self.assertEqual(round(r["net_sale"]), 941_265_948)
        self.assertEqual(round(r["later_rent"]), 814)
        self.assertEqual(round(r["power_price"]*100, 1), 13.1)
        # Price both choices independently with the equipment paid up front.
        for discount in (0, .1):
            site = Campus(discount=discount)
            c = site.costs()
            r = site.renewal()
            run = c["annual"] - c["hardware"]
            def margin(rent, year):
                return (rent*c["sold_kw_months"] - run)/(1+discount)**year
            first = sum(margin(1000, t) for t in range(1, 4))
            last = sum(margin(r["later_rent"], t) for t in (4, 5))
            self.assertAlmostEqual(first + last, 2.5e9, places=4)
            self.assertAlmostEqual(first + r["net_sale"]/(1+discount)**3, 2.5e9, places=4)
            flat = Campus(discount=discount, price_kwh=r["power_price"])
            self.assertAlmostEqual(flat.costs()["price_kw_month"], 1000)
        with self.assertRaises(ValueError):
            site.renewal(first_years=5)

    def test_accept_a_lease_below_original_break_even(self):
        for rate in (0, .1):
            site = Campus(discount=rate)
            offer = site.renewal()
            self.assertAlmostEqual(site.lease_value(offer["later_rent"], 2),
                                   offer["net_sale"], places=4)
        self.assertEqual(round(site.equipment_cash(1000)/1e6), 721)
        self.assertEqual(round(site.equipment_cash(700)/1e6), 433)
        self.assertEqual(round(site.lease_value(700, 2)/1e6), 751)
        self.assertLess(600e6, site.lease_value(700, 2))
        self.assertLess(site.lease_value(700, 2), offer["net_sale"])
        for args in ((-100, 2), (700, 0), (float("nan"), 1)):
            with self.assertRaises(ValueError):
                site.lease_value(*args)

    def test_demand_charge(self):
        self.assertEqual(billing_mw(115, 60, 60), 97.5)
        self.assertEqual(billing_mw(115, 60, 115), 97.75)
        self.assertEqual(billing_mw(150, 60, 60), 127.5)
        self.assertEqual(billing_mw(115, 110, 115), 110)

    def test_credits_and_inline_emphasis(self):
        from reading import MARKDOWN
        prose = MARKDOWN.render("A *useful GPU-hour* buys work.\n\n*First* and *second*.")
        self.assertNotIn('class="credit"', prose)
        self.assertIn('<em>useful GPU-hour</em>', prose)
        credit = MARKDOWN.render("*Source — [the trace](minutes.csv).*")
        self.assertIn('<p class="credit"><em>Source', credit)
        self.assertIn('href="minutes.csv"', credit)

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
        self.assertEqual(len(urls),31)
        self.assertIn("https://auktionspunkt.de/auction/218-high-performance-hardware/", urls)
        self.assertIn('Revised 1 January 2027', text)
        self.assertIn('PDF snapshot of 31 December 2026', text)
        self.assertNotIn('citation_pdf_url', text)
        article = text.split('<div class="prose">')[1].split("</article>")[0]
        self.assertGreater(article.index('id="test"'), article.index('id="outlook"'))
        self.assertIn("€52,900", article)
        self.assertIn("$941 million", article)
        self.assertIn("$814 per sold kilowatt", article)
        self.assertIn('class="credit"', article)
        self.assertNotIn(r'\$', article)
        self.assertEqual(urls,{url.split("#")[0] for url in re.findall(r'href="(https:[^"]+)"',article)})
        self.assertNotIn("file://",text)

    def test_figure_and_deployment(self):
        from figure import chart
        from xml.etree import ElementTree
        ElementTree.fromstring(chart())
        self.assertEqual(chart(), (ROOT/"costs.svg").read_text(encoding="utf-8"))
        dist = ROOT / "dist"
        assets = {"ai-economics.pdf", "ai-economics-collection.pdf",
                  "ai-economics-2027-01-01-second-edition.pdf", "analysis.py", "references.bib", "costs.svg"}
        self.assertEqual({p.name for p in dist.iterdir()}, assets | {"index.html"})
        for asset in assets:
            self.assertEqual((dist/asset).read_bytes(), (ROOT/asset).read_bytes())
        self.assertEqual((dist/"index.html").read_bytes(), (ROOT/"ai-economics.html").read_bytes())
        self.assertIn('href="ai-economics.pdf"', (dist/"index.html").read_text(encoding="utf-8"))

    def test_local_preview_keeps_published_metadata(self):
        from publish import BASE, local_links
        canonical = f'<link rel="canonical" href="{BASE}orbit/">'
        other = '<a href="https://github.com/rharriszzz/ai-economics">Repository</a>'
        html = (canonical + f'<a href="{BASE}capacity/#rush">Rushes</a>'
                + f'<a href="{BASE}">{BASE}</a>' + other)
        self.assertEqual(local_links(html, 'orbit/index.html'),
                         canonical + '<a href="../capacity/index.html#rush">Rushes</a>'
                         + f'<a href="../index.html">{BASE}</a>' + other)
        self.assertEqual(local_links(f'<a href="{BASE}orbit/#series">Articles</a>', 'index.html'),
                         '<a href="orbit/index.html#series">Articles</a>')
