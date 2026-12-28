# Backtest report: test period, 2020-01-02 to 2026-12-24

Sonatel (SNTS), BRVM. Start: 10,000,000 FCFA. Cost: 1.3% per order. Net dividends included in every column.

## Main numbers

|  | Our system | Buy and hold | Small buy and hold |
|---|---|---|---|
| total return | +31.6% | +197.9% | +23.8% |
| yearly return | +4.0% | +16.8% | +3.1% |
| largest drawdown | -3.9% | -30.6% | -6.3% |
| trades | 8 |  |  |
| win rate | +100.0% |  |  |
| average win | +3.9% |  |  |
| average loss | +0.0% |  |  |
| worst trade | +0.3% |  |  |
| average share invested | +12.0% | +100.0% | +12.0% at the start |

Small buy and hold: on the first day it puts our average share in Sonatel, keeps it, and leaves the rest in cash.

Orders bigger than the volume really traded that day: 0 out of 16. In real life they would take several days.

## Targets and limits

| Target or limit | Result |  |
|---|---|---|
| Profit of 1% a month | 14 months out of 84, average +0.33% a month | missed |
| Loss of 2% at most per trade | worst +0.3% | not tested: no losing trade |
| Fall of 15% at most overall | largest -3.9% | respected |

## Profit by year

| Year | Our system | Buy and hold |
|---|---|---|
| 2020 | +4.0% | -11.9% |
| 2021 | +2.6% | +11.5% |
| 2022 | +2.9% | +16.0% |
| 2023 | +2.7% | +22.5% |
| 2024 | +1.4% | +32.6% |
| 2025 | +2.9% | +12.2% |
| 2026 | +11.9% | +43.5% |

## Did each factor help?
All five factors: +31.6%. The table shows the result without one of them.

| Without | Total return | Largest drawdown | Trades |
|---|---|---|---|
| volume | +28.4% | -6.0% | 6 |
| volatility | +34.5% | -7.1% | 5 |
| strength | +32.8% | -5.7% | 5 |
| index_trend | +25.5% | -3.3% | 9 |
| dividend_season | +40.8% | -4.1% | 5 |

## If orders cost less or more

| Cost per order | Total return |
|---|---|
| 0.6% | +41.8% |
| 1.3% | +31.6% |
| 2.0% | +24.5% |

![Account](test_chart.png)

Every trade and its reason: `test_trades.xlsx` or `test_trades.csv`. Every month: `test_months.csv`.
