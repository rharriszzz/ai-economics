"""Check the rendered Pages artifact. Run after website/build.py."""
from hashlib import sha256
from html.parser import HTMLParser
import json
from math import isfinite
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree

import bibtexparser
import rispy

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


class Document(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.ids = []
        self.links = []
        self.pictures = []
        self.chapters = []
        self.headings = 0
        self.feed((DIST / name).read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.append(values["id"])
        if tag == "h1":
            self.headings += 1
        if tag == "img":
            self.pictures.append(values)
        if tag == "a" and "chapter" in values.get("class", "").split():
            self.chapters.append(values["href"])
        for key in ["href", "src"]:
            if key in values:
                self.links.append(values[key])


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {p.name: Document(p.name) for p in DIST.glob("*.html")}

    def test_public_files(self):
        expected = set(("index.html cost.html power.html workloads.html space-hardware.html "
                        "hardware.html methods.html calculator-offline.html mark.svg orbit.svg "
                        "cost.svg sunlight.svg bandwidth.svg hardware.svg style.css scale.svg "
                        "scale.html missions.html lunarlink.html lunarlink.pdf plans.html references.html reading-guide.pdf "
                        "articles.bib references.bib references.ris").split())
        self.assertEqual({p.name for p in DIST.iterdir()}, expected)
        for path in DIST.iterdir():
            self.assertTrue(path.is_file() and not path.is_symlink())

    def test_internal_links_and_sections(self):
        for name, doc in self.pages.items():
            with self.subTest(name=name):
                self.assertEqual(doc.headings, 1)
                self.assertEqual(len(doc.ids), len(set(doc.ids)))
                for image in doc.pictures:
                    self.assertIn("alt", image)
                for link in doc.links:
                    url = urlsplit(link)
                    if url.scheme:
                        self.assertEqual(url.scheme, "https")
                        continue
                    self.assertFalse(url.netloc)
                    target = url.path or name
                    if target == "./":
                        target = "index.html"
                    self.assertTrue((DIST / target).is_file(), (name, link))
                    if url.fragment:
                        self.assertIn(url.fragment, self.pages[target].ids)

    def test_collection_links_to_the_nine_articles(self):
        cover = self.pages["index.html"]
        self.assertIn("series", cover.ids)
        base = "https://rharriszzz.github.io/ai-economics/"
        self.assertEqual(cover.chapters, [base, base + "capacity/", "cost.html", "power.html",
                                          "workloads.html", "space-hardware.html", "scale.html",
                                          "missions.html", "lunarlink.html"])

    def test_article_credits_and_optional_notes(self):
        for name in self.pages["index.html"].chapters[2:]:
            with self.subTest(name=name):
                html = (DIST / name).read_text(encoding="utf-8")
                self.assertEqual(html.count('<p class="credit">'), 1)
                credit = html.split('<p class="credit">')[1].split('</p>')[0]
                self.assertIn('Richard Harris', credit)
                self.assertIn('AI assistance', credit)
                for label in re.findall(r'<summary[^>]*>(.*?)</summary>', html, re.S):
                    self.assertTrue(label.strip())
                    self.assertNotIn(r'\$', label)

    def test_collected_edition(self):
        name = "ai-economics-2027-01-01-third-edition.pdf"
        link = "https://rharriszzz.github.io/ai-economics/" + name
        self.assertEqual(self.pages["index.html"].links.count(link), 1)
        self.assertIn(link, self.pages["references.html"].links)
        html = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn(">Third edition · 1 Jan 2027 (PDF, 65 pages)</a>", html)
        pdf = (ROOT.parent / name).read_bytes()
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertNotIn(b"file:///", pdf)
        self.assertNotEqual(pdf, (ROOT.parent / "ai-economics.pdf").read_bytes())

    def test_previous_collected_editions_are_unchanged(self):
        archives = {
            "ai-economics-collection.pdf":
                "77cd99f118c951a41d7772bc4f771a5dfbcfaae36997c00f6ccf567e48b9f8cd",
            "ai-economics-2027-01-01-second-edition.pdf":
                "2fdd61ea0e9af77c1790a7c852561bd8aa58d6e846b2cca80ee01ea9c2e8ee5a",
        }
        current = (ROOT.parent / "ai-economics-2027-01-01-third-edition.pdf").read_bytes()
        self.assertNotIn(sha256(current).hexdigest(), archives.values())
        for archive, digest in archives.items():
            with self.subTest(archive=archive):
                link = "https://rharriszzz.github.io/ai-economics/" + archive
                self.assertIn(link, self.pages["references.html"].links)
                self.assertNotIn(link, self.pages["index.html"].links)
                self.assertEqual(sha256((ROOT.parent / archive).read_bytes()).hexdigest(), digest)

    def test_all_chapters_feature_their_charts(self):
        for chapter, chart in (("cost", "cost"), ("power", "sunlight"),
                               ("workloads", "bandwidth"), ("space-hardware", "hardware"),
                               ("scale", "scale")):
            page = chapter + ".html"
            self.assertIn(page, self.pages["index.html"].links)
            self.assertIn(chart + ".svg", [im["src"] for im in self.pages[page].pictures])
            self.assertIn("hardware.html", self.pages[page].links)
            self.assertIn("methods.html", self.pages[page].links)

    def test_small_screen_charts(self):
        for name in self.pages["index.html"].chapters[2:7]:
            with self.subTest(name=name):
                html = (DIST / name).read_text(encoding="utf-8")
                svg, = re.findall(r'<svg [^>]*class="compact-chart".*?</svg>', html, re.S)
                plot = ElementTree.fromstring(svg)
                lines = plot.findall(".//{*}polyline")
                self.assertEqual(len(lines), 2)
                for line in lines:
                    points = line.get("points").split()
                    self.assertGreaterEqual(len(points), 2)
                    self.assertTrue(all(isfinite(float(c)) for p in points for c in p.split(",")))

    def test_live_and_downloadable_calculator(self):
        offline = (ROOT / "hardware.html").read_text(encoding="utf-8")
        live = (DIST / "hardware.html").read_text(encoding="utf-8")
        self.assertEqual(offline, (DIST / "calculator-offline.html").read_text(encoding="utf-8"))
        self.assertEqual(offline.split("<script>")[1].split("</script>")[0],
                         live.split("<script>")[1].split("</script>")[0])
        self.assertIn("calculator-offline.html", self.pages["hardware.html"].links)
        self.assertIn("space-hardware.html", self.pages["hardware.html"].links)
        self.assertFalse(self.pages["calculator-offline.html"].links)

    def test_citation_downloads(self):
        for asset in ("reading-guide.pdf", "lunarlink.pdf", "references.bib"):
            self.assertEqual((ROOT / asset).read_bytes(), (DIST / asset).read_bytes())
        bib = bibtexparser.loads((DIST / "references.bib").read_text(encoding="utf-8")).entries
        ris = rispy.loads((DIST / "references.ris").read_text(encoding="utf-8"))
        self.assertEqual(len(bib), 60)
        self.assertEqual(bib[58]["ID"], "Lang2020")
        self.assertEqual(bib[59]["ID"], "Chaikin2004")
        self.assertEqual(bib[26]["ID"], "Lunarlink2026")
        self.assertEqual(bib[27]["ID"], "LunarlinkOrbits2026")
        self.assertEqual(bib[36]["ID"], "FCCLunarlink2026")
        self.assertEqual(bib[44]["ID"], "Lindley2020")
        self.assertEqual(bib[55]["ID"], "Lincoln2014LLCS")
        self.assertEqual(bib[56]["ID"], "Gale2026Pano")
        self.assertEqual(bib[57]["ID"], "McCarthy2025Bellfield")
        self.assertEqual(len(bib), len(ris))
        for i, (a, b) in enumerate(zip(bib, ris), 1):
            self.assertIn(f"ref-{i}", self.pages["references.html"].ids)
            self.assertEqual(a["ID"], b["id"])
            self.assertEqual(a["title"].strip("{}"), b["title"])
            self.assertEqual(a.get("doi"), b.get("doi"))
            self.assertEqual([a["url"]], b["urls"])
            if a["author"].startswith("{"):
                # BibTeX braces protect institutional names containing "and".
                self.assertEqual([a["author"].strip("{}")], b["authors"])
            else:
                self.assertEqual(len(a["author"].split(" and ")), len(b["authors"]))
        self.assertEqual(ris[0]["authors"][0], "Agüera y Arcas, Blaise")
        self.assertEqual(ris[4]["id"], "Lyu2026Orbital")
        self.assertEqual(ris[22]["doi"], "10.5281/zenodo.22698121")
        for file in ("references.ris", "references.bib", "articles.bib", "reading-guide.pdf"):
            self.assertIn(file, self.pages["references.html"].links)

    def test_each_article_has_its_own_citation(self):
        articles = bibtexparser.loads((DIST / "articles.bib").read_text(encoding="utf-8")).entries
        self.assertEqual(len({a["ID"] for a in articles}), 10)
        for entry in articles:
            page = urlsplit(entry["url"]).path.split("/")[-1]
            doc = self.pages[page]
            self.assertIn("cite", doc.ids)
            self.assertIn("articles.bib", doc.links)
            self.assertIn("references.html", doc.links)
            self.assertIn(entry["url"], doc.links)
            self.assertIn('name="citation_title"', (DIST / page).read_text(encoding="utf-8"))
            revision = '31 December 2026' if page == 'plans.html' else '1 January 2027'
            self.assertIn('revised ' + revision, entry['note'])
            collected = page in self.pages["index.html"].chapters
            self.assertEqual("third edition" in entry["note"], collected)
            html = (DIST / page).read_text(encoding="utf-8")
            self.assertEqual("· Third edition</div>" in html, collected)

    def test_embedded_calculators_and_source_files(self):
        for name, ident in (("scale.html", "production"), ("missions.html", "mission"),
                            ("lunarlink.html", "delay")):
            self.assertIn(ident, self.pages[name].ids)
            self.assertIn("#" + ident, self.pages[name].links)
            html = (DIST / name).read_text(encoding="utf-8")
            self.assertNotIn("/* MODEL */", html)
            self.assertGreater(html.index(f'id="{ident}"'), html.index("AI assistance"))
            self.assertIn('<details class="tool">', html)
        prefix = "https://github.com/rharriszzz/ai-economics/blob/main/orbit/"
        for page in self.pages.values():
            for link in page.links:
                if link.startswith(prefix):
                    self.assertTrue((ROOT / link[len(prefix):]).is_file(), link)

    def test_lunar_comparison(self):
        page = (DIST / "lunarlink.html").read_text(encoding="utf-8")
        self.assertIn("lunarlink.html", self.pages["index.html"].links)
        self.assertIn("lunarlink.pdf", self.pages["lunarlink.html"].links)
        self.assertNotIn('citation_pdf_url', page)
        self.assertIn('PDF snapshot of 31 December 2026', page)
        self.assertTrue((DIST / "lunarlink.pdf").read_bytes().startswith(b"%PDF-"))
        self.assertIn('name="citation_publication_date" content="2026/12/31"', page)
        self.assertIn('name="citation_publication_date" content="2026/12/22"',
                      (DIST / "workloads.html").read_text(encoding="utf-8"))
        model = json.loads(page.split("const secondsPerTrip = ")[1].split(";")[0])
        self.assertEqual(set(model), {"12", "1000", "100000"})
        for kb, rates in model.items():
            self.assertEqual(set(rates), {"10", "100", "1000", "10000"})
            for rate, (low, moon) in rates.items():
                transfer = int(kb) * 8000 / (int(rate) * 1e6)
                self.assertAlmostEqual(low, .040 + transfer)
                self.assertAlmostEqual(moon, 768800000 / 299792458 + transfer)
        for trips in (1, 25, 100):
            for delta in model["12"]["100"]:
                self.assertIn(f"{10 + trips * delta:.2f} s", page)
