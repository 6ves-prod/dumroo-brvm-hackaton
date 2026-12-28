# 5-factor trading decision system: Sonatel on the BRVM

Every evening, five factors vote on the Sonatel share (SNTS), listed on the BRVM, the West African
regional stock exchange. The system then decides to buy, sell or wait, and writes down why.
It is tested on daily prices from 2013 to 2026, with trading costs. No real money is used.

The design, its limits and the AI log are in [DESIGN.md](DESIGN.md).

## Results

| 2020-2026, never used to choose the rules | Our system | Buy and hold |
|---|---|---|
| Total return, costs included | +31.6% | +197.9% |
| Largest fall | -3.9% | -30.6% |
| Trades | 8 | |

The system falls much less and earns much less, mostly because it invests only 12% of the money on average.
It misses its target of 1% a month. [DESIGN.md](DESIGN.md) explains why.

![Account on 2020-2026](step5_backtest/reports/test_chart.png)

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
| 4. Turn the votes into a decision | `step4_decision/` | `python -m step4_decision.decisions` | `decisions.xlsx` |
| 5a. Backtest every group of five, keep one | `step5_backtest/` | `python -m step5_backtest.select_factors` | `groups_2013_2019.csv` |
| 5b. Backtest the group we kept | `step5_backtest/` | `python -m step5_backtest.report train` (or `test`) | `reports/` |

`python demo.py 2018-02-19` shows the decision of one evening. `python -m pytest` runs 11 checks on made-up prices.
The decision rule comes before the backtest, because the backtest replays that rule on past days to compare the groups.
The group we kept is written in `config.py`, and step 4 shows its votes. Steps 2 to 5a only use 2013-2019. The rules were frozen in a git commit before the first run on 2020-2026.

- `config.py` holds every setting: periods, thresholds, costs, risk limits, dividends.
- `step3_factors/kept/` and `step3_factors/rejected/` hold one file per factor, with its question, its measure and its vote.
- `step4_decision/engine.py` turns the votes into a decision, a stop and a number of shares.

To rebuild the data, run `python -m step1_data.download_data`, then `check_bdfin`, `clean_data` and `export_excel`
the same way. Prices come from Sikafinance; doubtful days were checked against
[BFIN](https://bfin.brvm.org/), the official BRVM database. Dividends come from BRVM and Sonatel notices
and from the financial press.
