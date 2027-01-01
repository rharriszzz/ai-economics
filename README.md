# AI Economics

Richard Harris · [Read the collection online](https://rharriszzz.github.io/ai-economics/orbit/#series) · [All projects](https://rharriszzz.github.io/)

The company selling an AI computer can make money on delivery. How many
useful answers must the buyer sell to make money too?

## Read the collection

**[Who pays for the next AI data center?](AI-ECONOMICS.md)**

Eight old graphics cards go to auction in Munich. A scientific research company
books time on the same generation of chip through 2029. How much of a
\$2.5 billion equipment bill can a developer afford to write off in year three?

**[Could AI satellites be the peaker plants of computing?](capacity/README.md)**

At 3:10 one afternoon a rush ends. At 3:11 another begins. A week of Azure
traffic shows what a dispatcher can gain by waiting a minute. A three-week
rental shows what a second satellite can do to the price of the first.

### Orbital Inference

1. **[Can cheaper launches make orbital AI competitive?](orbit/README.md)**
   Half the launch bill disappears. A small loss of computing power each year eats nearly the entire saving.
2. **[Can a satellite keep a 175 kW computer running?](orbit/POWER.md)**
   NASA saved a cloud-watching radar by turning it off at night. What would a computer operator pay to stay open?
3. **[Would satellites train AI models or answer questions?](orbit/WORKLOADS.md)**
   A request to shorten an answer may take a few dozen bytes. The next computer could have gigabytes of catching up to do.
4. **[How much worse can a space computer be and still be competitive?](orbit/HARDWARE.md)**
   A slower computer can earn its keep if it runs hot enough. The price of taking a square meter off the radiator can decide the sale.
5. **[What if we build a million satellites?](orbit/SCALE.md)**
   The millionth vehicle meets the target. The whole order misses it. Lockheed’s TriStar factory offers a lesson in what happens when the design changes.

### Two missions

**[What should an orbital computer observe?](orbit/MISSIONS.md)**

A satellite image showed a California wildfire within a minute of the first
glow on a ground camera. Firefighters were dispatched before the satellite
alarm. Would a faster processor have changed the outcome?

**[Does Lunarlink put AI on the Moon?](orbit/LUNARLINK.md)**

A relay can see around the Moon. Can it get an answer from Earth before a
rover works out what to do for itself?

Richard Harris developed these independent articles and programs with AI assistance.
The articles distinguish operating records and flight results from proposals
and hypothetical prices. See the [questions about demand](PLANS.md) and
[questions about spacecraft](orbit/PLANS.md) that remain open.

## Cite the work

The articles were first published in December 2026 and revised on 1 January 2027.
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
