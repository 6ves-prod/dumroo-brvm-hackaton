# 5-factor trading decision system: Sonatel on the BRVM

Every evening, a decision tree reads five factors about the Sonatel share (SNTS), listed on the BRVM, the West African
regional stock exchange. It classifies the day as buy, wait or sell, and writes down why.
It is tested on daily prices from 2013 to 2026, with trading costs. No real money is used.

**Website:** <https://6ves-prod.github.io/dumroo-brvm-hackaton/> (its files are on the `gh-pages` branch)

The design, its limits and the AI log are in [DESIGN.md](DESIGN.md).
The same page, the backtest report and the slides are also in [docs/](docs/) as PDF files.

## Results

| 2020-2026, not used to choose or train the tree | Decision tree | Simple vote of the factors | Buy and hold |
|---|---|---|---|
| Total return, costs included | +18.2% | +31.6% | +197.9% |
| Largest fall | -5.6% | -3.9% | -30.6% |
| Trades | 27 | 8 | |

The tree falls much less than the share, mostly because it invests only 14.5% of the money on average. It misses its target
of 1% a month and does worse than our first, simpler system. [DESIGN.md](DESIGN.md) says so and explains why.

![The decision tree](step4_decision/tree.png)
![Account on 2020-2026](step5_backtest/reports/tree_test_chart.png)

## Setup (Windows, Python 3.13)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## The five steps

Each step has its own folder and leaves a file to open before the next one.

| Step | Folder | Command | What to open |
|---|---|---|---|
| 1. Clean the data | `step1_data/` | see below | `data/brvm_data.xlsx` |
| 2. Label each day | `step2_labels/` | `python -m step2_labels.labels` | `labels.xlsx` |
| 3. Compute the nine factors | `step3_factors/` | `python -m step3_factors.factors` | `factors.xlsx` |
| 4. Learn the tree and draw it | `step4_decision/` | `python -m step4_decision.tree` | `tree.png` |
| 5a. Choose the size of the tree | `step5_backtest/` | `python -m step5_backtest.select_tree` | `trees_2016_2019.csv` |
| 5b. Backtest the tree | `step5_backtest/` | `python -m step5_backtest.tree_report train` (or `test`) | `reports/tree_*` |

`python demo.py 2019-02-19` shows the decision of one evening. `python -m pytest` runs 14 checks on made-up prices.
Steps 2 to 5a only use 2013-2019. The tree was frozen in a git commit before its run on 2020-2026.

The first system, a vote with equal weights, is kept as a comparison: `python -m step5_backtest.select_factors` chose its five factors,
`python -m step4_decision.decisions` shows its votes and `python -m step5_backtest.report train` (or `test`) tests it.

- `config.py` holds every setting: periods, thresholds, costs, risk limits, dividends.
- `step3_factors/kept/` and `step3_factors/rejected/` hold one file per factor, with its question, its measure and its vote.
- `step4_decision/engine.py` turns the answer into an order, a stop and a number of shares. Both systems share it.

To rebuild the data, run `python -m step1_data.download_data`, then `check_bdfin`, `clean_data` and `export_excel`
the same way. Prices come from Sikafinance; doubtful days were checked against
[BFIN](https://bfin.brvm.org/), the official BRVM database. Dividends come from BRVM and Sonatel notices
and from the financial press.
