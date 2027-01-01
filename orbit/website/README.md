# Publishing Orbital Inference

The [site](https://rharriszzz.github.io/ai-economics/orbit/) is built from the
five chapters, the observation and Lunarlink articles, methods, reading guide and open questions.
Edit the Markdown in the orbit directory.
Keep the title and repository navigation as the first two blocks. The
builder replaces that navigation with website links and generates the
contents list from second-level headings. The short landing-page
introductions live in `website/build.py`. The collection index also links to
the campus and capacity articles. When changing titles, update the index and
the repository README together.

The collection shares [reading.py](../../reading.py) and [style.css](../../style.css).
The orbital build appends `website/style.css` to the shared styles. Run the
[collection build](../../README.md#reproduce-and-build) for a local preview
with all nine articles linked. The separate orbital build below links to
the public campus and capacity articles.

The articles use the original SVGs at large sizes. On phones,
`website/phone_figures.py` and the shared `compact_chart.py` generate
simpler plots from the models. Tap one to open the full-size SVG.

The live hardware calculator uses the same script and controls as `hardware.html`.
The build adds site navigation to the live page and provides an independent
copy of the original HTML for offline use. The satellite drawing is an
original schematic illustration. It does not depict a particular vehicle
or specify dimensions.

## Citations and embedded calculators

Keep `references.bib` in the order of the numbered notes in `REFERENCES.md`.
Separate entries with one blank line. Update the topic links in
`website/citations.py` when adding entries. The build parses BibTeX, creates
the linked bibliography, exports `references.ris` and generates `articles.bib`
from page titles and URLs. `CITATION.cff` describes the software.
`reading-guide.pdf` preserves the 22 December 2026 guide.
`lunarlink.pdf` preserves the 31 December 2026 article. Keep their edition
dates visible wherever they are linked. For new snapshots print the built
HTML in Chrome with A4 paper, background graphics, CSS page sizes and no
browser headers or footers. The reading view omits interactive tools in print.
For a local print, resolve relative article links against the canonical
page URL first. Check that the PDF links open the public site.
Check publication dates and citation metadata when revising an article.

The `<!-- interactive -->` marker after the manufacturing, mission and lunar
articles places each calculator in a collapsed panel. The original section
links open the appropriate panel. `website/experiments.py` supplies model
output at build time. The three HTML fragments in this folder use the data
locally in the browser. All article text and tables remain available with
scripting disabled.

## Preview

From the orbit directory with Python 3.14, run the following commands.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r website/requirements.txt
.venv/bin/python -m unittest -v
.venv/bin/python website/build.py
.venv/bin/python -m unittest discover -s website -v
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local preview](http://127.0.0.1:8000/) and check all seven
articles, figure links, tables, citation downloads and calculator presets.
The website renderer uses the pinned packages listed in requirements.txt.
The numerical calculators still use only the Python standard library.

Pushes to main run the tests and publish the collection, with these files under
`/ai-economics/orbit/` through GitHub Actions. Pull requests run the checks without
deploying. The Pages source in repository settings is GitHub Actions.
