"""Build the GitHub Pages site from the public articles and selected assets."""
from html import escape
from pathlib import Path
import re
import shutil
import sys

from citations import article_bib, connect_topics, sources
from experiments import interactive

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent))
from reading import (COLLECTION_PDF, EDITION, MARKDOWN, MODIFIED, REPO, REVEAL,
                     REVISED, SITE as COLLECTION, header, tables, title_block, tool)
from phone_figures import FIGURES

SITE = COLLECTION + "orbit/"
CHAPTERS = [
    ("README.md", "cost.html", "Cost per useful hour",
     "Halving the launch bill sounds irresistible. The value of an empty room on Earth could matter more."),
    ("POWER.md", "power.html", "Power and cooling",
     "NASA kept a radar in service by turning it off at night. A weather station in the Southern Ocean gives us an idea of what it missed."),
    ("WORKLOADS.md", "workloads.html", "Training or inference?",
     "A reader asks for a shorter answer. The next computer may need gigabytes of notes to pick up the conversation."),
    ("HARDWARE.md", "space-hardware.html", "Space hardware",
     "A computer in orbit reset sixteen times on a single pass. Two tests later it went silent. What had failed?"),
    ("SCALE.md", "scale.html", "Mass production",
     "How does a factory forget how to build an airplane? A provision in the machinists’ contract at Lockheed offers a clue."),
]
MISSIONS = ("MISSIONS.md", "missions.html", "Observation missions",
            "A weather satellite had a picture of a California fire within a minute of the first glow on camera. By the time the software spotted it, help was on the way.")
LUNAR = ("LUNARLINK.md", "lunarlink.html", "Lunarlink",
         "The driver of a Soviet rover steered clear of boulders. A geologist wanted a closer look. Which decisions should a rover make for itself?")
GUIDE = ("REFERENCES.md", "references.html", "Research guide",
         "Flight tests, operating records and engineering studies behind the articles.")
PLANS = ("PLANS.md", "plans.html", "Open questions",
         "Which measurements and purchasing decisions could change the answer?")
METHODS = ("METHODS.md", "methods.html", "Methods and sources",
           "Trace the hardware assumptions, power prices and equations behind the cost comparison.")
ESSAYS = CHAPTERS + [MISSIONS, LUNAR]
PAGES = ESSAYS + [METHODS, GUIDE, PLANS]
DEST = {source: page for source, page, *_ in PAGES}
CHARTS = ("cost.svg", "sunlight.svg", "bandwidth.svg", "hardware.svg", "scale.svg")
DOWNLOADS = ("references.bib", "reading-guide.pdf", "lunarlink.pdf")
ASSETS = ("style.css", "orbit.svg", "mark.svg")
TOOLS = {
    "scale.html": ("production", "Price a production run"),
    "missions.html": ("mission", "Compare instruments and orbits"),
    "lunarlink.html": ("delay", "Compare response times"),
}


def edition(page, *, citation=False):
    issued = "31 December 2026" if page == LUNAR[1] else "22 December 2026"
    collected = citation and page in {item[1] for item in ESSAYS}
    return f"{issued}, revised {revision(page)}" + (f", {EDITION.lower()}" if collected else "")


def revision(page):
    return "31 December 2026" if page == PLANS[1] else REVISED


def footer():
    return f"""<footer class="end"><div class="wrap">
<a href="index.html#series">All articles</a>
<a href="references.html">Research guide</a><a href="methods.html">Methods</a>
<a href="plans.html">Open questions</a><a href="hardware.html">Hardware calculator</a>
<a href="{REPO}/tree/main/orbit">GitHub</a><a href="https://rharriszzz.github.io/">All projects</a>
</div></footer>"""


def document(page, title, description, content):
    url = SITE + (page if page != "index.html" else "")
    metadata = ""
    if page in DEST.values():
        metadata = f"""<meta name="author" content="Richard Harris">
<meta name="citation_author" content="Harris, Richard">
<meta name="citation_title" content="{escape(title)}">
<meta name="citation_publication_date" content="2026/12/{'31' if page == LUNAR[1] else '22'}">
<meta property="article:modified_time" content="{'2026-12-31' if page == PLANS[1] else MODIFIED}">
<meta name="citation_public_url" content="{url}">"""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · Orbital inference</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#091b2e">
<link rel="canonical" href="{url}">
{metadata}
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<link rel="icon" href="mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
{header()}
<main id="main">{content}</main>
{footer()}
</body>
</html>
"""


def home():
    stories = [
        (COLLECTION, "Data centers", "Who pays for the next AI data center?",
         "A scientist would like to keep renting an old computer. Why might the owner of the building want it out?"),
        (COLLECTION + "capacity/", "Computing capacity", "Could AI satellites be the peaker plants of computing?",
         "At 3:10 the rush is over. At 3:11 another begins. One quiet minute in a week of Azure traffic could cost a supplier 6,367 requests."),
    ]
    for source, url, label, description in ESSAYS:
        title = (ROOT / source).read_text(encoding="utf-8").splitlines()[0][2:]
        stories.append((url, label, title, description))
    cards = []
    for index, (url, label, title, description) in enumerate(stories):
        if index == 2:
            cards.append('<h3>Orbital Inference</h3>')
        cards.append(f"""<a class="chapter" href="{url}">
<span class="eyebrow">{escape(label)}</span>
<strong>{escape(title)}</strong><span>{escape(description)}</span></a>""")
    content = f"""
<section class="cover"><div class="wrap">
<div class="intro"><p class="eyebrow">Orbital Inference · Richard Harris</p>
<h1>Could AI cost <em>less in orbit?</em></h1>
<p>Take one computer, give it five years in space and count the answers it can sell.
What would it take to beat a data center on Earth?</p>
<a href="cost.html">Read the cost comparison →</a></div>
<img class="spacecraft" src="orbit.svg" width="960" height="600" alt="Concept illustration of a satellite with solar arrays and radiators crossing Earth’s horizon.">
</div></section>
<section class="wrap series" id="series" aria-labelledby="contents">
<div class="series-heading">
<h2 id="contents">AI Economics</h2>
<a href="{COLLECTION}{COLLECTION_PDF}" type="application/pdf" download>{EDITION} · 1 Jan 2027 (PDF, 65 pages)</a>
</div>
<div class="chapters">{''.join(cards)}</div>
<nav class="resources" aria-label="Further reading"><a href="references.html">Research guide</a>
<a href="methods.html">Methods and sources</a><a href="plans.html">Open questions</a>
<a href="cost.html#three-videos">Three videos</a>
<a href="references.html#how-to-cite-this-work">Cite the series</a></nav>
<p class="note">Independent analysis and code by Richard Harris, prepared with AI assistance.</p>
</section>"""
    return document("index.html", "Could AI cost less in orbit?",
                    "The AI Economics collection. A data center on Earth, a week of AI traffic and seven articles about computing in space.", content)


def local_url(url):
    if url.startswith(SITE):
        return url[len(SITE):] or "index.html"
    source, _, fragment = url.partition("#")
    if source in DEST:
        return DEST[source] + ("#" + fragment if fragment else "")
    if url == "CITATION.cff":
        return f"{REPO}/blob/main/orbit/{url}"
    if url.endswith(".py"):
        return f"{REPO}/blob/main/orbit/{url}"
    return url


def article(entry, bib, bibliography):
    source, page, label, description = entry
    text = (ROOT / source).read_text(encoding="utf-8")
    title, navigation, body = text.split("\n\n", 2)
    if not title.startswith("# ") or "](" not in navigation:
        raise ValueError(f"Review the article heading and navigation in {source}")
    title = title[2:]
    body = body.split("\n**Next** ·")[0]
    body = re.sub(r"^\[Read the series online\].*\n", "", body)
    tokens = MARKDOWN.parse(body)
    sections = []
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag in ("h2", "h3"):
            name = tokens[i + 1].content
            anchor = re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")
            token.attrSet("id", anchor)
            if token.tag == "h2":
                sections.append(f'<a href="#{anchor}">{escape(name)}</a>')
        for child in token.children or []:
            if child.type == "link_open":
                url = local_url(child.attrGet("href"))
                child.attrSet("href", url)
                if url.endswith((".bib", ".ris")):
                    child.attrSet("download", url)
    prose = MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
    prose = tables(prose)
    def figure(match):
        image, path, caption = match.groups()
        small = FIGURES[path]()
        return (f'<figure><a href="{path}" aria-label="Full-size chart. {caption}">'
                f'{image}{small}</a><figcaption>{caption}</figcaption></figure>')

    prose = re.sub(r'<p>(<img src="([^"]+\.svg)" alt="([^"]*)"[^>]*>)</p>', figure, prose)
    if page in TOOLS:
        target, name = TOOLS[page]
        if prose.count("<!-- interactive -->") != 1:
            raise ValueError(f"Check calculator position in {source}")
        prose = prose.replace("<!-- interactive -->", tool(interactive(page), name))
        sections.append(f'<a class="js" href="#{target}">{name}</a>')
    if entry == GUIDE:
        prose = connect_topics(prose) + bibliography
        sections.append('<a href="#bibliography">Bibliography</a>')
    sections.append('<a href="#cite">Cite this page</a>')
    index = PAGES.index(entry)
    kicker = f"Orbital Inference · {index + 1} / {len(CHAPTERS)}" if entry in CHAPTERS else label
    previous = PAGES[index - 1] if index else None
    next_page = PAGES[(index + 1) % len(PAGES)]
    before = (f'<a href="{previous[1]}">← {previous[2]}</a>' if previous else
              '<a href="index.html#series">← All articles</a>')
    content = f"""
<article class="reading">
{title_block(title, kicker, edition(page), sections, collected=entry in ESSAYS)}
<div class="prose">{prose}
<details id="cite"><summary>Cite this page</summary>
<p>Richard Harris. “{escape(title)}” <em>Orbital Inference</em>, {edition(page, citation=True)}.
<a href="{SITE}{page}">{SITE}{page}</a></p>
<pre><code>{escape(bib)}</code></pre>
<a href="articles.bib" download>Series BibTeX</a> ·
<a href="references.html#how-to-cite-this-work">Sources and code</a> ·
<a href="{REPO}/blob/main/orbit/{source}">Article on GitHub</a>
</details></div>
<nav class="next" aria-label="Continue reading">{before}<a href="{next_page[1]}">{next_page[2]} →</a></nav>
</article>{REVEAL}"""
    return document(page, title, description, content)


def calculator():
    # Keep the standalone download self-contained. Add site navigation only in dist.
    html = (ROOT / "hardware.html").read_text(encoding="utf-8")
    prefix = f"""<link rel="canonical" href="{SITE}hardware.html">
<link rel="icon" href="mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
<body class="calculator">
{header()}
<main id="main">"""
    return html.replace("<main>", prefix, 1).replace("</main>", """<p class="return">
<a href="space-hardware.html">← Read the hardware article</a> ·
<a href="calculator-offline.html" download>Save the calculator for offline use</a></p></main>""", 1).replace(
        "</html>", footer() + "\n</body>\n</html>")


def build(output):
    pages = {"index.html": home(), "hardware.html": calculator(),
             "calculator-offline.html": (ROOT / "hardware.html").read_text(encoding="utf-8")}
    bibliography, ris = sources(ROOT / "references.bib")
    citations = []
    for entry in PAGES:
        source, page, *_ = entry
        title = (ROOT / source).read_text(encoding="utf-8").splitlines()[0][2:]
        bib = article_bib(page, title, SITE, edition(page, citation=True))
        citations.append(bib)
        pages[page] = article(entry, bib, bibliography)
    exports = {"articles.bib": "\n\n".join(citations) + "\n", "references.ris": ris}
    output.mkdir(exist_ok=True)
    allowed = set(pages) | set(CHARTS + DOWNLOADS + ASSETS) | set(exports)
    if output.is_symlink() or any(p.is_symlink() or p.name not in allowed for p in output.iterdir()):
        raise ValueError("Build into an empty folder or an existing Pages build")
    for name, html in (pages | exports).items():
        (output / name).write_text(html, encoding="utf-8")
    for folder, names in ((ROOT, CHARTS + DOWNLOADS), (HERE, ASSETS)):
        for name in names:
            if (folder / name).is_symlink():
                raise ValueError(f"Unexpected symlink for {name}")
            if name == "style.css":
                css = (ROOT.parent / name).read_text(encoding="utf-8") + (folder / name).read_text(encoding="utf-8")
                (output / name).write_text(css, encoding="utf-8")
            else:
                shutil.copyfile(folder / name, output / name)
    print(f"Built {len(pages)} pages and {len(allowed)-len(pages)} assets.")


if __name__ == "__main__":
    build(ROOT / "dist")
