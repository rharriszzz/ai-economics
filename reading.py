"""Shared reading view for the collection. The individual editions stay portable."""
from html import escape, unescape
import re

from markdown_it import MarkdownIt

SITE = "https://rharriszzz.github.io/ai-economics/"
REPO = "https://github.com/rharriszzz/ai-economics"
REVISED = "1 January 2027"
MODIFIED = "2027-01-01"
EDITION = "Third edition"
COLLECTION_PDF = "ai-economics-2027-01-01-third-edition.pdf"
MARKDOWN = MarkdownIt("commonmark", {"html": True}).enable("table")


def paragraph(renderer, tokens, index, options, env):
    """Only a whole paragraph in emphasis is a source or author credit.

    CSS :only-child ignores text nodes, so a single italicized term in a
    long paragraph would otherwise switch the entire paragraph to small type.
    """
    parts = tokens[index + 1].children or []
    if (parts and parts[0].type == "em_open" and parts[-1].type == "em_close"
            and not any(part.type == "em_close" for part in parts[:-1])):
        tokens[index].attrSet("class", "credit")
    return renderer.renderToken(tokens, index, options, env)


MARKDOWN.add_render_rule("paragraph_open", paragraph)


def header():
    return f"""<a class="skip" href="#main">Skip to article</a>
<header class="mast"><div class="wrap">
<a class="brand" href="{SITE}">AI Economics</a>
<nav aria-label="Collection"><a href="{SITE}capacity/">Capacity</a>
<a href="{SITE}orbit/">In orbit</a><a href="{SITE}orbit/#series">All articles</a></nav>
</div></header>"""


def title_block(title, label, edition, links, *, collected=True):
    issued, revised = re.split(r", revised | · Revised ", edition)
    if collected:
        label = f"{label} · {EDITION}"
    return f"""<div class="headline">
<div class="eyebrow">{escape(label)}</div>
<h1>{escape(title)}</h1>
<div class="byline"><span>Richard Harris · {escape(issued)} <span class="revision">Revised {escape(revised)}</span></span>
<details class="contents"><summary>Contents</summary>
<nav aria-label="On this page">{''.join(links)}</nav></details></div>
</div>"""


def tables(html):
    """Make each wide table a keyboard-scrollable region even without scripts."""
    def table(match):
        name = escape(unescape(re.sub('<[^>]*>', '', match[1]).strip()))
        return (f'<div class="scroll" role="region" aria-label="{name}" tabindex="0">'
                + match[0] + '</div>')
    return re.sub(r'<table>.*?<th\b[^>]*>(.*?)</th>.*?</table>', table, html, flags=re.S)


def tool(fragment, label):
    return (f'<details class="tool"><summary>{escape(label)}</summary>'
            f'{fragment}</details>')


# Leave the article and its footnotes usable with scripting disabled. The tool
# markup itself also starts hidden until each calculator initializes.
REVEAL = """<script>
function revealTarget() {
  const target = document.getElementById(location.hash.slice(1));
  if (!target) return;
  let revealed = false;
  for (let panel = target.closest("details"); panel; panel = panel.parentElement.closest("details")) {
    if (panel.open) continue;
    panel.open = true;
    revealed = true;
  }
  if (revealed) target.scrollIntoView();
}
window.addEventListener("hashchange", revealTarget);
revealTarget();
</script>"""


def sections(text, slugs, topics, calculator, chart=None):
    """Render the two features whose public section ids predate the headings."""
    text, _, _ = text.partition("<!-- repository -->")
    title, byline, _, body = text.split("\n\n", 3)
    parts = body.strip().split("\n---\n")
    if not title.startswith("# ") or REVISED not in byline or body.count("<!-- calculator -->") != 1:
        raise ValueError("Check title, revision and calculator position")
    output = []
    for slug, topic, part in zip(slugs, topics, parts, strict=True):
        # Old heading links in the Markdown should not create empty paragraphs.
        content = re.sub(r'<p>(<a id="[^"]+"></a>)</p>', r'\1',
                         tables(MARKDOWN.render(part.strip())))
        if slug == "rush" and chart:
            content, count = re.subn(r'<p><img src="rush.svg" alt="([^"]*)"[^>]*></p>',
                                     rf'<figure aria-label="\1">{chart}</figure>', content)
            if count != 1:
                raise ValueError("Expected the rush figure once")
        content = content.replace("<!-- calculator -->", calculator)
        output.append(f'<section id="{slug}">{content}</section>')
    links = [f'<a href="#{s}">{escape(t)}</a>' for s, t in zip(slugs, topics)]
    return title[2:], byline.strip("*").removeprefix("Richard Harris · "), links, "".join(output)
