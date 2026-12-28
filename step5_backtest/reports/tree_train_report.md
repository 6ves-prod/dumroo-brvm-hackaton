# Decision tree report: train period, 2016-01-04 to 2019-12-31

Sonatel (SNTS), BRVM. Start: 10,000,000 FCFA. Cost: 1.3% per order. Net dividends included. Each day is classified by a tree trained on earlier years only, and never after 2019.

## Main numbers

|  | Decision tree | Vote of the five factors | Buy and hold |
|---|---|---|---|
| total return | -0.6% | +1.4% | -12.2% |
| yearly return | -0.2% | +0.3% | -3.2% |
| largest drawdown | -3.7% | -4.5% | -29.8% |
| trades | 19 | 5 |  |
| win rate | +47.4% | +40.0% |  |
| average win | +0.7% | +2.5% |  |
| average loss | -0.7% | -1.2% |  |
| worst trade | -1.6% | -1.8% |  |
| average share invested | +7.1% | +3.5% | +100.0% |

Putting 7.1% of the money in Sonatel on the first day and never selling would give -0.9%.

## Was the tree right?

Accuracy: 50.8%. Always answering "wait": 73.3%.
Balanced accuracy, where the three classes count the same: 44.4%. At random: 33.3%.

| The tree said | Really buy | Really wait | Really sell |
|---|---|---|---|
| buy | 70 | 201 | 42 |
| wait | 30 | 406 | 83 |
| sell | 14 | 113 | 23 |

## Targets and limits

| Target or limit | Result |  |
|---|---|---|
| Profit of 1% a month | 1 months out of 48, average -0.01% a month | missed |
| Loss of 2% at most per trade | worst -1.6% | respected |
| Fall of 15% at most overall | largest -3.7% | respected |

## Profit by year

| Year | Decision tree | Vote of the five factors | Buy and hold |
|---|---|---|---|
| 2016 | -0.5% | -2.6% | +2.2% |
| 2017 | -1.2% | -1.1% | +0.0% |
| 2018 | -1.3% | +1.9% | -22.6% |
| 2019 | +2.4% | +3.3% | +11.1% |

## Did each factor help?
The tree is trained again without one of them.

| Without | Total return | Largest drawdown | Trades |
|---|---|---|---|
| volume | -7.4% | -8.9% | 14 |
| volatility | -3.6% | -6.1% | 19 |
| strength | -15.1% | -15.3% | 23 |
| index_trend | -6.5% | -7.1% | 22 |
| dividend_season | -2.0% | -4.9% | 19 |

## If orders cost less or more

| Cost per order | Total return |
|---|---|
| 0.6% | +4.9% |
| 1.3% | -0.6% |
| 2.0% | -4.4% |

![Account](tree_train_chart.png)

Every trade and its path in the tree: `tree_train_trades.xlsx`.
