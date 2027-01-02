"""Build the capacity article with its inline figure and optional booking calculator."""
from base64 import b64encode
import json
import shutil
import sys
from html import escape
from pathlib import Path

import bibtexparser
import rispy
from market import HOURS, GROUND, SPACE, ORBIT
from compact_chart import plot
from reading import MODIFIED, REPO, REVEAL, SITE, header, sections, title_block, tool

sys.path.insert(0, str(ORBIT / 'website'))
from citations import PlainRIS, ris_entry
from arrivals import load
from rush_chart import chart, curve

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
SLUGS = ('choice', 'rush', 'market', 'speed', 'training', 'price', 'shortage', 'decision')
TOPICS = ('One quiet minute', 'A week of traffic', 'Three weeks of computing',
          'Response times', 'Ordinary jobs', 'The price of a booking', 'Shortages',
          'The second satellite')


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def records(group):
    entries = bibtexparser.loads(read(group+'.bib')).entries
    rows = [ris_entry(r) for r in entries]
    (OUT / (group+'.ris')).write_text(rispy.dumps(rows, implementation=PlainRIS), encoding='utf-8')
    return entries


def phone_chart():
    rows = load()
    requests = curve(rows, 'requests')
    tokens = curve(rows, 'output_tokens')
    return plot('Share of the excess still to arrive', 'Minutes before help arrives',
                [(d, str(d)) for d in range(0, 31, 5)],
                [(p/4, f'{p*25}%') for p in range(5)],
                [('Requests', enumerate(requests)), ('Output tokens', enumerate(tokens))],
                marks=[(0, 15, requests[15], f'{requests[15]:.0%}', 6, -9),
                       (1, 15, tokens[15], f'{tokens[15]:.0%}', -6, 20)])


def build(draft=False):
    OUT.mkdir(exist_ok=True)
    for name in ['references.bib', 'article.bib', 'minutes.csv'] + ([] if draft else ['capacity.pdf']):
        shutil.copyfile(ROOT / name, OUT / name)
    refs = records('references')
    article = records('article')[0]
    model = json.dumps(dict(space=SPACE*.80*HOURS, ground=GROUND*.80*HOURS, rate=GROUND))
    slider = read('calculator.html').replace('/* LOGIC */', read('price.js')).replace('/* ANNUAL */',model)
    pic = chart()
    (OUT/'rush.svg').write_text(pic, encoding='utf-8')
    title, date, links, prose = sections(read('README.md'), SLUGS, TOPICS,
                                         tool(slider, 'Price a booking on Earth and in orbit'),
                                         chart=pic + phone_chart())
    if title != article['title'].strip('{}'):
        raise ValueError('Update the title of the capacity citation')
    links += ['<a class="js" href="#calculate">Booking calculator</a>',
              '<a href="#sources">Sources and data</a>']
    entries = ''.join(f'<li><a href="{escape(r["url"])}">{escape(r["title"].strip("{}"))}</a> · {escape(r["note"])}</li>' for r in refs)
    icon = b64encode((ROOT.parent / "favicon.svg").read_bytes()).decode("ascii")
    pdf = '' if draft else ' · <a href="capacity.pdf">PDF snapshot of 31 December 2026</a>'
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/svg+xml" sizes="any" href="data:image/svg+xml;base64,{icon}">
<title>{escape(title)}</title>
<link rel="canonical" href="{SITE}capacity/">
<meta name="author" content="Richard Harris">
<meta name="description" content="Two minutes is the typical rush in a week of Azure traffic. Who would still pay for help after fifteen minutes?">
<meta name="citation_author" content="Harris, Richard">
<meta name="citation_publication_date" content="2026/12/26">
<meta property="article:modified_time" content="{MODIFIED}">
<meta name="citation_title" content="{escape(title)}">
<meta name="citation_public_url" content="{SITE}capacity/">
<meta property="og:title" content="{escape(title)}">
<meta property="og:url" content="{SITE}capacity/">
<style>{read('../style.css')}{read('../calculator.css')}{read('article.css')}</style></head>
<body>{header()}
<main id="main" class="reading"><article>
{title_block(title, 'Computing capacity', date, links)}
<div class="prose">{prose}</div>
</article></main>
<footer class="notes" id="sources">
<h2>Sources and calculations</h2>
<p>Richard Harris · {date} · <a href="article.bib" download>Article BibTeX</a> · <a href="article.ris" download>RIS</a>{pdf}</p>
<p>All {len(refs)} references · <a href="references.bib" download>BibTeX</a> · <a href="references.ris" download>RIS</a></p>
<p><a href="{REPO}/blob/main/capacity/METHODS.md">Methods and reproducibility</a> · <a href="{REPO}/tree/main/capacity">Python code</a> · <a href="minutes.csv" download>Minute counts (CSV)</a> · <a href="rush.svg" download>Chart</a></p>
<details><summary>Browse the sources</summary><ol>{entries}</ol></details>
<p>Minute counts derived from the Microsoft Azure Public Dataset, aggregated by Richard Harris and shared under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
<nav class="next"><a href="#main">Back to the article</a><a href="{SITE}orbit/cost.html">Can cheaper launches make orbital AI competitive? →</a></nav>
<a href="https://rharriszzz.github.io/">Richard Harris · All projects</a>
</footer>{REVEAL}</body></html>"""
    (OUT/'index.html').write_text(html, encoding='utf-8')


if __name__ == '__main__':
    build('--draft' in sys.argv)
