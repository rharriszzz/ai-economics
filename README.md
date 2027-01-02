# AI Economics

Richard Harris · [Read the collection online](https://rharriszzz.github.io/ai-economics/orbit/#series) · [Third edition (PDF, 65 pages)](ai-economics-2027-01-01-third-edition.pdf) · [All projects](https://rharriszzz.github.io/)

The company selling an AI computer can make money on delivery. How many
useful answers must the buyer sell to make money too?

## Read the collection

**[Who pays for the next AI data center?](AI-ECONOMICS.md)**

In Munich two used processors of the same design sell for €8,750 and €4,600.
Elsewhere a research company books time on that design into 2029. What matters
more to the building owner, the price of an old computer or the rent on its
replacement?

**[Could AI satellites be the peaker plants of computing?](capacity/README.md)**

At 3:10 one afternoon a rush ends. At 3:11 another begins. A week of Azure
traffic shows what a dispatcher can gain by waiting a minute. A three-week
rental shows what a second satellite can do to the price of the first.

### Orbital Inference

1. **[Can cheaper launches make orbital AI competitive?](orbit/README.md)**
   A rocket company offers half-price launches. The decisive question could be how soon a tenant will move into an empty room on Earth.
2. **[Can a satellite keep a 175 kW computer running?](orbit/POWER.md)**
   NASA saved a cloud-watching radar by turning it off at night. A weather station on Macquarie Island gives us a clue to what it missed.
3. **[Would satellites train AI models or answer questions?](orbit/WORKLOADS.md)**
   A request to shorten an answer may take a few dozen bytes. The next computer could have gigabytes of catching up to do.
4. **[How much worse can a space computer be and still be competitive?](orbit/HARDWARE.md)**
   One pass through intense radiation, sixteen resets. Could the way the computer was switched off help explain why it failed?
5. **[What if we build a million satellites?](orbit/SCALE.md)**
   Lockheed needed fewer hours to build its 112th TriStar than its 181st. How good must a new design be to justify disrupting a production line?

### Two missions

**[What should an orbital computer observe?](orbit/MISSIONS.md)**

A satellite image showed a California wildfire within a minute of the first
glow on a ground camera. Firefighters were dispatched before the satellite
alarm. Would a faster processor have changed the outcome?

**[Does Lunarlink put AI on the Moon?](orbit/LUNARLINK.md)**

What should a rover do when it comes to a boulder? The driver of Lunokhod
and the geologist in the control room had different ideas.

Richard Harris developed these independent articles and programs with AI assistance.
The articles distinguish operating records and flight results from proposals
and hypothetical prices. See the [questions about demand](PLANS.md) and
[questions about spacecraft](orbit/PLANS.md) that remain open.

## Cite the work

The articles first appeared in December 2026. The third collected edition
of 1 January 2027 follows the decisions behind the prices, from selling used
computers after a lease expires to finding customers for a lunar relay.
All three collected editions bear the same date.
Give the author, article title, edition and URL. For a calculation, include the
Git commit and any inputs you changed.

* [Campus sources](references.bib) and [calculations](analysis.py)
* [Capacity citation](capacity/article.bib), [references](capacity/references.bib)
  and [methods](capacity/METHODS.md)
* [Orbital research guide](orbit/REFERENCES.md), [methods](orbit/METHODS.md)
  and [article citations](https://rharriszzz.github.io/ai-economics/orbit/articles.bib)

The [minute counts](capacity/minutes.csv) and [chart](capacity/rush.svg) were
derived by Richard Harris from the conversation trace in the
[Microsoft Azure Public Dataset](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md)
by aggregating requests and tokens by minute.
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ·
[Stojkovic et al., DynamoLLM](https://doi.org/10.1109/HPCA61900.2025.00102).

### Earlier editions

The [51-page second edition](ai-economics-2027-01-01-second-edition.pdf)
and [its source files and calculations](https://github.com/rharriszzz/ai-economics/tree/b2a64bb0af8df844371eee83c5d67ead81624195)
preserve the previous versions of all nine articles.

The [47-page first edition](ai-economics-collection.pdf) preserves all nine articles
as they first appeared on 1 January 2027. The [corresponding source files and calculations](https://github.com/rharriszzz/ai-economics/tree/355abe86a149756aa2f43222d79f7cd54a3b8c47)
are available together.

The [campus](ai-economics.pdf), [capacity](capacity/capacity.pdf) and
[Lunarlink](orbit/lunarlink.pdf) PDFs preserve the 31 December 2026 editions.
The [orbital reading guide PDF](orbit/reading-guide.pdf) is from 22 December 2026.

The [earlier campus PDF](https://github.com/rharriszzz/ai-economics/blob/260c1b1f9274c4e43b3a5402d497962e9ba93a70/ai-economics.pdf)
and [earlier capacity PDF](https://github.com/rharriszzz/ai-economics/blob/260c1b1f9274c4e43b3a5402d497962e9ba93a70/capacity/capacity.pdf)
preserve the editions before the December 31 update.

This is the working repository for the collection. The original
[Orbital Inference edition](https://rharriszzz.github.io/orbital-inference/)
remains at its published address. Its history through
[8fa4e95](https://github.com/rharriszzz/orbital-inference/commit/8fa4e95fdb5da7678156d235c9d9c5fe58f62cc2)
is part of this repository. For files before the import, browse the earlier
commit at its original root.

## Reproduce and build

Run the numerical models with Python 3.11 or newer. No network is needed.

```sh
python3 analysis.py
python3 capacity/arrivals.py
python3 capacity/market.py
python3 orbit/economics.py
python3 orbit/power.py
python3 orbit/workloads.py
python3 orbit/hardware.py
python3 orbit/manufacturing.py
python3 orbit/observation_power.py
python3 orbit/latency.py
python3 orbit/check_papers.py
```

For the website and tests use Python 3.14 and Node.js 22 or newer.
From the repository root run the following.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python publish.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory publication
```

Open [the local collection](http://127.0.0.1:8000/orbit/#series) or
`publication/orbit/index.html` in Chrome. The build tests each directory,
checks links and citations, and copies the public files to `publication/`.
Article links in the assembled edition stay within the preview. Research
sources, GitHub links and the original editions still point outside it.
GitHub Actions deploys on pushes to main. Pull requests run the checks
without deployment.

Edit [AI-ECONOMICS.md](AI-ECONOMICS.md), [capacity/README.md](capacity/README.md)
or the [orbital articles](orbit/website/README.md). For a new capacity
figure run `python3 -c 'from rush_chart import chart; print(chart(), end="")' > rush.svg`
from the capacity folder. Print editions are dated snapshots. For a new
one, print the appropriate built HTML in Chrome using A4, background graphics
and no browser headers or footers. Check every page before replacing a PDF.
