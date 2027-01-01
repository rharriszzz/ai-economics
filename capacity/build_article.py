"""Build the capacity article, with inline graphics and a portable calculator."""
from base64 import b64encode
import json
import re
import shutil
import sys
from html import escape
from pathlib import Path

import bibtexparser
from markdown_it import MarkdownIt
import rispy
from market import HOURS, GROUND, SPACE, ORBIT
from rush_chart import chart

sys.path.insert(0, str(ORBIT / 'website'))
from citations import PlainRIS, ris_entry

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
SITE = 'https://rharriszzz.github.io/ai-economics/'
CODE = 'https://github.com/rharriszzz/ai-economics/'
SLUGS = ('choice', 'market', 'rush', 'training', 'speed', 'price', 'shortage', 'decision')
TOPICS = ('The two calls', 'Offers', 'A week of traffic', 'Training', 'Speed', 'Costs', 'Shortages', 'Insurance')


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def records(group):
    entries = bibtexparser.loads(read(group+'.bib')).entries
    rows = [ris_entry(r) for r in entries]
    (OUT / (group+'.ris')).write_text(rispy.dumps(rows, implementation=PlainRIS), encoding='utf-8')
    return entries


def build(draft=False):
    OUT.mkdir(exist_ok=True)
    for name in ['references.bib', 'article.bib', 'minutes.csv'] + ([] if draft else ['capacity.pdf']):
        shutil.copyfile(ROOT / name, OUT / name)
    refs = records('references')
    title = records('article')[0]['title'].strip('{}')
    parts = read('README.md').strip().split('\n---\n')
    heading, byline, _, parts[0] = parts[0].split('\n\n', 3)
    assert heading == '# '+title and len(parts) == len(SLUGS)
    model = json.dumps(dict(space=SPACE*.80*HOURS, ground=GROUND*.80*HOURS))
    slider = read('calculator.html').replace('/* LOGIC */', read('price.js')).replace('/* ANNUAL */',model)
    pic = chart()
    (OUT/'rush.svg').write_text(pic, encoding='utf-8')
    md = MarkdownIt('commonmark', {'html':True}).enable('table')
    pages, nav = [], []
    for i, (slug, topic, part) in enumerate(zip(SLUGS, TOPICS, parts),1):
        nav.append(f'<a href="#{slug}"><b>{i:02}</b> {topic}</a>')
        content = md.render(part.strip()).replace('<table>',f'<div class="scroll" tabindex="0" role="region" aria-label="{topic} table"><table>').replace('</table>','</table></div>')
        if slug == 'rush':
            content, count = re.subn(r'<p><img src="rush.svg" [^>]*></p>', f'<figure>{pic}</figure>', content)
            assert count == 1
        content = content.replace('<!-- calculator -->', slider)
        if i==1:
            content = '<h1>'+title+'</h1>'+content
        pages.append(f'''<section id="{slug}"><header><span>AI economics</span><span>{i:02} &nbsp; / &nbsp; {topic}</span></header>
<article>{content}</article><footer><span>Richard Harris · Revised 31 December 2026</span><span>{i:02} &nbsp; / &nbsp; 08</span></footer></section>''')
    entries = ''.join(f'<li><a href="{escape(r["url"])}">{escape(r["title"].strip("{}"))}</a> · {escape(r["note"])}</li>' for r in refs)
    icon = b64encode((ROOT.parent / "favicon.svg").read_bytes()).decode("ascii")
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/svg+xml" sizes="any" href="data:image/svg+xml;base64,{icon}">
<title>{title}</title>
<link rel="canonical" href="{SITE}capacity/">
<meta name="author" content="Richard Harris">
<meta name="description" content="Who would pay for computing in orbit on short notice? Explore 27 million requests, the cost of a three-week rental and an interactive price calculator.">
<meta name="citation_author" content="Harris, Richard">
<meta name="citation_publication_date" content="2026/12/26">
<meta property="article:modified_time" content="2026-12-31">
<meta name="citation_title" content="{title}">
<meta name="citation_pdf_url" content="{SITE}capacity/capacity.pdf">
<meta property="og:title" content="{title}">
<meta property="og:url" content="{SITE}capacity/">
<style>{read('../style.css')}{read('article.css')}</style></head>
<body><div class="mast"><div><span>{byline.strip('*')}</span>
<a href="capacity.pdf">Read the PDF</a><a href="#calculate">Try the calculator ↓</a><a href="#sources">Cite &amp; download</a></div></div>
<div class="collection"><a href="{SITE}">Who pays for the next AI data center? →</a><a href="{SITE}orbit/">Orbital Inference series →</a>
<a href="{SITE}orbit/lunarlink.html">Does Lunarlink put AI on the Moon? →</a></div>
<nav aria-label="Sections">{''.join(nav)}</nav>
<main>{''.join(pages)}</main>
<div class="notes" id="sources">
<h2>Sources and calculations</h2>
<p>Cite this article · Richard Harris, 26 December 2026, revised 31 December 2026 · <a href="article.bib" download>BibTeX</a> · <a href="article.ris" download>RIS</a></p>
<p>All {len(refs)} references · <a href="references.bib" download>BibTeX</a> · <a href="references.ris" download>RIS</a></p>
<p><a href="{CODE}blob/main/capacity/METHODS.md">Methods and reproducibility</a> · <a href="{CODE}tree/main/capacity">Python code</a> · <a href="minutes.csv" download>Minute counts (CSV)</a> · <a href="rush.svg" download>Chart</a></p>
<details><summary>Browse the sources</summary><ol>{entries}</ol></details>
<p>Minute counts derived from the Microsoft Azure Public Dataset, aggregated by Richard Harris and shared under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
<p>Continue reading · <a href="{SITE}">Who pays for the next AI data center?</a> · <a href="{SITE}orbit/">Orbital Inference</a></p>
<a href="https://rharriszzz.github.io/">All projects</a> · <a href="#choice">Back to the top ↑</a>
</div></body></html>'''
    (OUT/'index.html').write_text(html, encoding='utf-8')


if __name__ == '__main__':
    build('--draft' in sys.argv)
