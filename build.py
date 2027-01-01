"""Build a portable, local HTML edition of the six-section article."""
from base64 import b64encode
from html import escape
import json
import shutil
from pathlib import Path

from markdown_it import MarkdownIt

from analysis import Campus

ROOT = Path(__file__).resolve().parent
TOPICS = ("Who profits", "Model builders", "Customers", "A 100 MW campus", "Grid limits", "The outlook")
SLUGS = ("income", "models", "customers", "campus", "power", "outlook")


def source(name):
    return (ROOT/name).read_text(encoding="utf-8")


def attachment(name, label):
    data = b64encode((ROOT/name).read_bytes()).decode()
    return f'<a download="{name}" href="data:text/plain;base64,{data}">{label}</a>'


def build():
    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    parts = source("AI-ECONOMICS.md").strip().split("\n---\n")
    assert len(parts) == len(TOPICS)
    title, date, _, parts[0] = parts[0].split("\n\n", 3)
    title = title[2:]
    pages = []
    menu = []
    # The calculator uses the same annual charges as the Python model.
    capital = {life: Campus(equipment_years=life, price_kwh=0).costs()["annual"]
               for life in range(2, 9)}
    calc = source("calculator.html").replace("/* CAPITAL */", json.dumps(capital))
    for i, (part, label, slug) in enumerate(zip(parts, TOPICS, SLUGS), 1):
        menu.append(f'<a href="#{slug}"><b>{i:02}</b> {label}</a>')
        content = md.render(part.strip())
        content = content.replace("<table>", '<div class="scroll" role="region" tabindex="0" aria-label="Data table"><table>')
        content = content.replace("</table>", "</table></div>").replace("<!-- calculator -->", calc)
        if i == 1:
            content = f'<h1>{escape(title)}</h1>' + content
        pages.append(f"""<section id="{slug}">
<header><span>AI economics</span><span>{i:02} &nbsp; / &nbsp; {label}</span></header>
<article>{content}</article>
<footer><span>Richard Harris · Revised 31 December 2026</span><span>{i:02} &nbsp; / &nbsp; 06</span></footer></section>""")
    icon = b64encode((ROOT / "favicon.svg").read_bytes()).decode("ascii")
    edition = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/svg+xml" sizes="any" href="data:image/svg+xml;base64,{icon}">
<title>{escape(title)}</title>
<link rel="canonical" href="https://rharriszzz.github.io/ai-economics/">
<meta name="description" content="Which AI companies can make money? Explore what customers will pay, what 100 MW costs, and where the grid is already a constraint.">
<meta name="author" content="Richard Harris">
<meta name="citation_title" content="{escape(title)}">
<meta name="citation_author" content="Harris, Richard">
<meta name="citation_publication_date" content="2026/12/23">
<meta property="article:modified_time" content="2026-12-31">
<meta name="citation_pdf_url" content="https://rharriszzz.github.io/ai-economics/ai-economics.pdf">
<meta property="og:title" content="{escape(title)}">
<meta property="og:url" content="https://rharriszzz.github.io/ai-economics/">
<style>{source('style.css')}</style></head>
<body><div class="mast"><div><span>{escape(date.strip('*'))}</span><a href="ai-economics.pdf">Read the PDF</a><a href="#test">Try the calculator ↓</a></div></div>
<div class="collection"><a href="https://rharriszzz.github.io/ai-economics/capacity/">Could AI satellites be the peaker plants of computing? →</a>
<a href="https://rharriszzz.github.io/ai-economics/orbit/">Orbital Inference series →</a>
<a href="https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html">Does Lunarlink put AI on the Moon? →</a></div>
<nav aria-label="Sections">{''.join(menu)}</nav>
<main>{''.join(pages)}</main>
<div class="notes">Richard Harris · <a href="https://rharriszzz.github.io/">All projects</a> · <a href="https://github.com/rharriszzz/ai-economics">GitHub</a> · {attachment('references.bib', 'BibTeX references')} ·
{attachment('analysis.py', 'Python calculations')} · <a href="#income">Back to the top ↑</a></div>
</body></html>
"""
    (ROOT/"ai-economics.html").write_text(edition, encoding="utf-8")
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    files = ("ai-economics.pdf", "references.bib", "analysis.py", "costs.svg")
    if dist.is_symlink() or any(f.is_symlink() or f.name not in (*files, "index.html") for f in dist.iterdir()):
        raise ValueError("Unexpected files in the publication directory")
    (dist / "index.html").write_text(edition, encoding="utf-8")
    for name in files:
        if (ROOT / name).is_symlink():
            raise ValueError("Expected a regular file")
        shutil.copyfile(ROOT / name, dist / name)
    count = edition.count('href="https:')
    print(f"Built {len(pages)} sections and {count} source links.")


if __name__ == "__main__":
    build()
