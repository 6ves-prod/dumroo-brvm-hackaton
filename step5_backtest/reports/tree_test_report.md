# Decision tree report: test period, 2020-01-02 to 2026-12-24

Sonatel (SNTS), BRVM. Start: 10,000,000 FCFA. Cost: 1.3% per order. Net dividends included. Each day is classified by a tree trained on earlier years only, and never after 2019.

## Main numbers

|  | Decision tree | Vote of the five factors | Buy and hold |
|---|---|---|---|
| total return | +18.2% | +31.6% | +197.9% |
| yearly return | +2.4% | +4.0% | +16.8% |
| largest drawdown | -5.6% | -3.9% | -30.6% |
| trades | 27 | 8 |  |
| win rate | +59.3% | +100.0% |  |
| average win | +1.7% | +3.9% |  |
| average loss | -0.8% | +0.0% |  |
| worst trade | -1.6% | +0.3% |  |
| average share invested | +14.5% | +12.0% | +100.0% |

Putting 14.5% of the money in Sonatel on the first day and never selling would give +28.7%.

## Was the tree right?

Accuracy: 26.2%. Always answering "wait": 66.1%.
Balanced accuracy, where the three classes count the same: 38.0%. At random: 33.3%.

| The tree said | Really buy | Really wait | Really sell |
|---|---|---|---|
| buy | 320 | 989 | 115 |
| wait | 22 | 86 | 29 |
| sell | 53 | 74 | 49 |

## Targets and limits

| Target or limit | Result |  |
|---|---|---|
| Profit of 1% a month | 13 months out of 84, average +0.20% a month | missed |
| Loss of 2% at most per trade | worst -1.6% | respected |
| Fall of 15% at most overall | largest -5.6% | respected |

## Profit by year

| Year | Decision tree | Vote of the five factors | Buy and hold |
|---|---|---|---|
| 2020 | -2.2% | +4.0% | -11.9% |
| 2021 | +1.6% | +2.6% | +11.5% |
| 2022 | +1.5% | +2.9% | +16.0% |
| 2023 | +3.9% | +2.7% | +22.5% |
| 2024 | +3.9% | +1.4% | +32.6% |
| 2025 | +2.3% | +2.9% | +12.2% |
| 2026 | +6.2% | +11.9% | +43.5% |

## Did each factor help?
The tree is trained again without one of them.

| Without | Total return | Largest drawdown | Trades |
|---|---|---|---|
| volume | -0.0% | -7.0% | 38 |
| volatility | +21.1% | -7.8% | 17 |
| strength | +8.8% | -5.9% | 29 |
| index_trend | +14.9% | -6.6% | 23 |
| dividend_season | +18.2% | -5.6% | 27 |

## If orders cost less or more

| Cost per order | Total return |
|---|---|
| 0.6% | +31.4% |
| 1.3% | +18.2% |
| 2.0% | +9.4% |

![Account](tree_test_chart.png)

Every trade and its path in the tree: `tree_test_trades.xlsx`.
