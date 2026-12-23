# Who pays for the next AI data center?

[Read the article](https://rharriszzz.github.io/ai-economics/) · [Try the calculator](https://rharriszzz.github.io/ai-economics/#test) · [Six-page PDF](ai-economics.pdf) · [24 references in BibTeX](references.bib)

Richard Harris · 23 December 2026

A supplier can make money the day a computer ships. The operator has years
of work ahead to recover the purchase price. What would customers have
to pay for that investment to work?

[The article](AI-ECONOMICS.md) compares reported operating results, examines
what would bring two model builders to break-even and follows one customer’s
economics down to the price of a resolved support case. It also asks when
the electricity grid could hold up a new project.

[![Annual cost of an illustrative 100 MW campus, with computing equipment accounting for 659.5 million dollars of a total 898.6 million.](costs.svg)](https://rharriszzz.github.io/ai-economics/#campus)

The model uses the terrestrial assumptions from [Orbital Inference](https://rharriszzz.github.io/orbital-inference/methods.html).
The campus is hypothetical. Company disclosures, third-party reporting and
the author’s scenarios are distinguished in the text. This independent
article and the calculations were prepared with AI assistance.

## Reproduce the results

Run `python3 analysis.py` with Python 3.9 or later. The calculations use
the standard library. To change the assumptions, edit `Campus` or import
it in a Python shell.

```python
from analysis import Campus
site = Campus(equipment_years=3, utilization=0.6)
print(site.costs()["price_kw_month"])
```

## Rebuild the website

Use Python 3.14 and run the following from the repository root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python figure.py
.venv/bin/python build.py
.venv/bin/python -m unittest -v
```

Edit `AI-ECONOMICS.md` for the article, `calculator.html` for the controls
and `style.css` for layout. The build generates `ai-economics.html` for
local reading and a separate `dist/` folder for GitHub Pages. The PDF is
a dated print edition. Regenerate it from the final HTML in Google Chrome
with A4 paper and browser headers and footers disabled when revising the text.

Each push to main runs tests and publishes the selected files in `dist/`.
No analytics or external scripts are used.
