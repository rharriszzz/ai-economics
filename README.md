# AI Economics

Richard Harris · [All projects](https://rharriszzz.github.io/)

**[Does Lunarlink put AI on the Moon?](https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html) · 31 December 2026**

What did SpaceX ask to build, and where would a lunar mission run its AI?
Compare a rover making a decision on its own with a computer that has to
ask Earth for help 25 times. The revision also covers lunar power, satellite
production, delivery costs and the evidence for a paying customer.

[Compare response times](https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html#delay) · [Three-page PDF](orbit/lunarlink.pdf) · [Sources](orbit/REFERENCES.md#lunarlink-sources) · [Timing model](orbit/latency.py)

**[Could AI satellites be the peaker plants of computing?](https://rharriszzz.github.io/ai-economics/capacity/)**

The utility needs three hours of relief. An AI laboratory needs three weeks
of computing starting tomorrow. Who might pay to use a satellite? Follow
27 million requests through a week of traffic, compare the price of waiting
and see which jobs could run nearly as fast in orbit.

[Try the price calculator](https://rharriszzz.github.io/ai-economics/capacity/#calculate) · [Eight-page PDF](capacity/capacity.pdf) · [Article and source](capacity/) · [Methods and data](capacity/METHODS.md)

[![After 15 minutes, 43 percent of the excess requests and 23 percent of the excess output tokens remain in an Azure sample.](capacity/rush.svg)](https://rharriszzz.github.io/ai-economics/capacity/#rush)

Chart derived from the [Microsoft Azure Public Dataset](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md)
by aggregating conversation requests by minute. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [DynamoLLM](https://doi.org/10.1109/HPCA61900.2025.00102).

## Read the collection

| Question | Article | Reproduce or explore |
| --- | --- | --- |
| Will the biggest AI companies earn a profit? | [Who pays for the next AI data center?](https://rharriszzz.github.io/ai-economics/) · [PDF](ai-economics.pdf) | [Price a 100 MW campus](https://rharriszzz.github.io/ai-economics/#test) · [Model](analysis.py) |
| Can a space computer compete with one on Earth? | [Orbital Inference](https://rharriszzz.github.io/ai-economics/orbit/) · [Five articles](orbit/) | [Hardware](https://rharriszzz.github.io/ai-economics/orbit/hardware.html) · [Mass production](https://rharriszzz.github.io/ai-economics/orbit/scale.html#production) |
| What would a satellite do best? | [Training or inference?](orbit/WORKLOADS.md) · [Observation missions](orbit/MISSIONS.md) | [Response times](https://rharriszzz.github.io/ai-economics/capacity/#speed) · [Mission calculator](https://rharriszzz.github.io/ai-economics/orbit/missions.html#mission) |

These independent articles and programs were developed with AI assistance.
The economic scenarios and network timings are sensitive to the assumed
hardware, prices, workloads and availability. [Open research questions](PLANS.md).

## Cite the work

Use the article title, author, date and URL for a conclusion. For calculations
also include the Git commit and changed inputs. The capacity study provides
[BibTeX and RIS](https://rharriszzz.github.io/ai-economics/capacity/#sources).
The earlier articles retain their separate [campus references](references.bib)
and [orbital research guide](https://rharriszzz.github.io/ai-economics/orbit/references.html).

The [earlier campus PDF](https://github.com/rharriszzz/ai-economics/blob/260c1b1f9274c4e43b3a5402d497962e9ba93a70/ai-economics.pdf)
and [earlier capacity PDF](https://github.com/rharriszzz/ai-economics/blob/260c1b1f9274c4e43b3a5402d497962e9ba93a70/capacity/capacity.pdf)
preserve the editions before the December 31 update.

This is the working repository for both studies. The original
[Orbital Inference edition](https://rharriszzz.github.io/orbital-inference/)
remains at its published address. Its history through
[8fa4e95](https://github.com/rharriszzz/orbital-inference/commit/8fa4e95fdb5da7678156d235c9d9c5fe58f62cc2)
is part of this repository. For files before the import, browse the earlier
commit at its original root.

## Reproduce and build

Run the numerical models with Python 3.11 or newer. No network is needed.

```sh
python3 analysis.py
python3 orbit/manufacturing.py
python3 orbit/latency.py
python3 capacity/arrivals.py
python3 capacity/market.py
```

For the website and tests use Python 3.14 and Node.js 22 or newer.
From the repository root run the following.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python publish.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory publication
```

The build tests each directory separately, checks site links and citations
and stages just the public files. Open the local root, `/capacity/` and
`/orbit/` directly for previews. Cross-article links point to the live site.
GitHub Actions deploys `publication/` on pushes to main. Pull requests run
the checks without deployment.

Edit [AI-ECONOMICS.md](AI-ECONOMICS.md), [capacity/README.md](capacity/README.md)
or the [orbital articles](orbit/website/README.md). For a new capacity
figure run `python3 -c 'from rush_chart import chart; print(chart(), end="")' > rush.svg`
from the capacity folder. Print editions are dated snapshots. For a new
one, print the appropriate built HTML in Chrome using A4, background graphics
and no browser headers or footers. Check every page before replacing a PDF.
