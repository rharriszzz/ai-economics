"""Build the self-contained campus article and its downloads."""
from base64 import b64encode
from html import escape
import json
import shutil
from pathlib import Path

from analysis import Campus
from reading import COLLECTION_PDF, MODIFIED, REPO, REVEAL, SITE, header, sections, title_block, tool

ROOT = Path(__file__).resolve().parent
TOPICS = ("The Munich auction", "A 100 MW campus", "The utility", "The lab", "Customers", "The next lease")
SLUGS = ("income", "campus", "power", "models", "customers", "outlook")


def source(name):
    return (ROOT/name).read_text(encoding="utf-8")


def attachment(name, label):
    data = b64encode((ROOT/name).read_bytes()).decode()
    return f'<a download="{name}" href="data:text/plain;base64,{data}">{label}</a>'


def build():
    capital = {life: Campus(equipment_years=life, price_kwh=0).costs()["annual"]
               for life in range(2, 9)}
    campus = Campus(price_kwh=0)
    terms = dict(equipment=campus.it_mw * campus.equipment_per_mw, rate=campus.discount,
                 site=-campus.equipment_cash(0))
    calc = (source("calculator.html").replace("/* CAPITAL */", json.dumps(capital))
            .replace("/* RENEWAL */", source("renewal.js"))
            .replace("/* TERMS */", json.dumps(terms)))
    title, date, links, prose = sections(source("AI-ECONOMICS.md"), SLUGS, TOPICS,
                                         tool(calc, "Price a 100 MW campus and its second lease"))
    links += ['<a class="js" href="#test">Campus calculator</a>',
              '<a href="#sources">Sources and calculations</a>']
    icon = b64encode((ROOT / "favicon.svg").read_bytes()).decode("ascii")
    edition = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/svg+xml" sizes="any" href="data:image/svg+xml;base64,{icon}">
<title>{escape(title)}</title>
<link rel="canonical" href="{SITE}">
<meta name="description" content="Two used graphics cards fetch very different prices in Munich. Who needs to know what an AI computer will be worth when its first tenant leaves?">
<meta name="author" content="Richard Harris">
<meta name="citation_title" content="{escape(title)}">
<meta name="citation_author" content="Harris, Richard">
<meta name="citation_publication_date" content="2026/12/23">
<meta property="article:modified_time" content="{MODIFIED}">
<meta name="citation_public_url" content="{SITE}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:url" content="{SITE}">
<style>{source('style.css')}{source('calculator.css')}</style></head>
<body>{header()}
<main id="main" class="reading"><article>
{title_block(title, 'Data centers', date, links)}
<div class="prose">{prose}</div>
</article></main>
<footer class="notes" id="sources">
<h2>Sources and calculations</h2>
<p>{attachment('references.bib', 'BibTeX references')} · {attachment('analysis.py', 'Python calculations')} ·
<a href="costs.svg">Annual cost chart</a> · <a href="ai-economics.pdf">PDF snapshot of 31 December 2026</a></p>
<nav class="next"><a href="#main">Back to the article</a><a href="{SITE}capacity/">Could AI satellites be the peaker plants of computing? →</a></nav>
<p><a href="{REPO}">GitHub</a> · <a href="https://rharriszzz.github.io/">Richard Harris · All projects</a></p>
</footer>{REVEAL}
</body></html>
"""
    (ROOT/"ai-economics.html").write_text(edition, encoding="utf-8")
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    files = ("ai-economics.pdf", "ai-economics-collection.pdf",
             "ai-economics-2027-01-01-second-edition.pdf", COLLECTION_PDF,
             "references.bib", "analysis.py", "costs.svg")
    if dist.is_symlink() or any(f.is_symlink() or f.name not in (*files, "index.html") for f in dist.iterdir()):
        raise ValueError("Unexpected files in the publication directory")
    (dist / "index.html").write_text(edition, encoding="utf-8")
    for name in files:
        if (ROOT / name).is_symlink():
            raise ValueError("Expected a regular file")
        shutil.copyfile(ROOT / name, dist / name)
    print(f"Built {len(SLUGS)} sections of {title}")


if __name__ == "__main__":
    build()
