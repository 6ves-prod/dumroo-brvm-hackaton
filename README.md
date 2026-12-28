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

![Account on 2020-2026](reports/test_chart.png)

## Setup (Windows, Python 3.13)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
python -m pytest              # 11 checks on made-up prices
python labels.py              # what the right answer was on each training day
python select_factors.py      # compare 9 candidates and all 126 groups of five
python report.py train        # backtest 2013-2019
python report.py test         # backtest 2020-2026, run only after the rules were frozen
python demo.py 2018-02-19     # the votes and the decision of one evening
```

The reports, charts and trade lists are written in `reports/`.

## Files

| File | Role |
|---|---|
| `config.py` | Every setting: periods, thresholds, costs, risk limits, dividends |
| `download_data.py`, `check_bdfin.py`, `clean_data.py`, `export_excel.py` | Build `data/brvm_data.xlsx` |
| `market_data.py` | Read the workbook and add the dividends |
| `factors.py` | The nine candidate factors |
| `labels.py`, `select_factors.py` | Choose five factors on 2013-2019 |
| `engine.py` | Votes to decision, stop and number of shares |
| `backtest.py` | Replay the days, compare with buy and hold |
| `report.py`, `demo.py` | Results and demonstration |

To rebuild the data, run `download_data.py`, `check_bdfin.py`, `clean_data.py` and `export_excel.py`
in this order. Prices come from Sikafinance; doubtful days were checked against
[BFIN](https://bfin.brvm.org/), the official BRVM database. Dividends come from BRVM and Sonatel notices
and from the financial press.
