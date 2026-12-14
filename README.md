# Volatility Skew and Credit Richness for Overnight Nifty Credit Spreads

**Volatility Skew and Credit Richness for Overnight Credit Spreads**

Independent quantitative research into a dual-alpha NIFTY options framework, emphasizing interpretable pricing signals, premium-decay confirmation and risk-aware monetization.

## Read the research

- [Working paper — equations and findings](paper.md)
- [Interactive publication source](docs/index.html) — GitHub Pages is intended to serve the interactive edition.

## Conceptual framework

| Stage | Research question |
|---|---|
| Alpha 1 — Volatility skew | Which side may be relatively mispriced? |
| Alpha 2 — Normalized credit richness | Is the indicated credit above its historical norm? |
| Decay and risk confirmation | Is premium likely to contract without excessive adverse expansion? |
| Monetization | How long should the spread be held to capture the premium? |

## Selected findings

- In the 2022–2026 historical research, adding credit richness increased simulated net P&L per trade from ₹690 to ₹1,639 in the tested strategy.
- In a common 46-entry cohort, the probability of reaching 50% net credit capture rose from 37% at 375 trading minutes to 59% at 750 minutes, with little further increase by 1,125 minutes.
- Conditional strict CE adverse semivariance shows supporting historical evidence for both decay and risk confirmation. Other confirmations have mixed or side-specific evidence.

These exploratory backtests are not live returns or guarantees. The historical sample informed strategy development; independent prospective validation is required.

## Repository contents

```text
paper.md          Research manuscript (LaTeX equations)
docs/index.html   Interactive static publication
docs/assets/      Conceptual framework, smile animation and charts
build.py          Publication builder
requirements.txt  Build dependency
```

## Local preview

```bash
python3 -m pip install -r requirements.txt
python3 build.py
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000. Equations use MathJax; all four visualizations are local HTML assets. To deploy on GitHub Pages, select the main branch and /docs directory in the repository's Pages settings.

No production trading engine, broker credentials, raw market data or private datasets are included. Full simulation reproducibility is not claimed. See the paper for assumptions, limitations and AI-assisted research disclosure.

**Publication status:** working draft; verify market-data redistribution rights before enabling public access. No license to redistribute third-party market data is implied.

