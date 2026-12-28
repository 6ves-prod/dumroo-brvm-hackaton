# Backtest report: train period, 2013-01-02 to 2019-12-31

Sonatel (SNTS), BRVM. Start: 10,000,000 FCFA. Cost: 1.3% per order. Net dividends included in every column.

## Main numbers

|  | Our system | Buy and hold | Small buy and hold |
|---|---|---|---|
| total return | +9.3% | +90.1% | +6.3% |
| yearly return | +1.3% | +9.6% | +0.9% |
| largest drawdown | -7.4% | -26.7% | -4.0% |
| trades | 10 |  |  |
| win rate | +50.0% |  |  |
| average win | +2.8% |  |  |
| average loss | -0.9% |  |  |
| worst trade | -1.8% |  |  |
| average share invested | +7.0% | +100.0% | +7.0% at the start |

Small buy and hold: on the first day it puts our average share in Sonatel, keeps it, and leaves the rest in cash.

Orders bigger than the volume really traded that day: 1 out of 20. In real life they would take several days.

## Targets and limits

| Target or limit | Result |  |
|---|---|---|
| Profit of 1% a month | 8 months out of 84, average +0.11% a month | missed |
| Loss of 2% at most per trade | worst -1.8% | respected |
| Fall of 15% at most overall | largest -7.4% | respected |

## Profit by year

| Year | Our system | Buy and hold |
|---|---|---|
| 2013 | +4.2% | +50.9% |
| 2014 | +1.8% | +19.4% |
| 2015 | +2.1% | +14.3% |
| 2016 | -3.0% | +5.1% |
| 2017 | -1.1% | +0.0% |
| 2018 | +1.9% | -19.6% |
| 2019 | +3.3% | +9.2% |

## Did each factor help?
All five factors: +9.3%. The table shows the result without one of them.

| Without | Total return | Largest drawdown | Trades |
|---|---|---|---|
| volume | +13.4% | -4.6% | 7 |
| volatility | +10.6% | -4.6% | 5 |
| strength | +2.3% | -6.7% | 8 |
| index_trend | +5.3% | -9.4% | 12 |
| dividend_season | +2.1% | -6.3% | 8 |

## If orders cost less or more

| Cost per order | Total return |
|---|---|
| 0.6% | +14.5% |
| 1.3% | +9.3% |
| 2.0% | +5.7% |

![Account](train_chart.png)

Every trade and its reason: `train_trades.xlsx` or `train_trades.csv`. Every month: `train_months.csv`.
