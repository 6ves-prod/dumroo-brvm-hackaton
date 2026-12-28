# Design, limits and AI log

## The decision
Every evening a **decision tree** classifies the day as buy, wait or sell from five factors. It learned its questions
from labelled days: buy when the price is more than 3% higher 10 sessions later, sell when more than 3% lower, otherwise wait.
The order is filled at the next opening. Each trade is saved with its path in the tree, and `step4_decision/tree.png` draws it.
We chose a tree because its answers can be read and explained.

| Factor | Our idea | Weight in the tree |
|---|---|---|
| Strength against the index | When Sonatel falls far behind the BRVM Composite, it tends to catch up | 49% |
| Index trend | One share rarely rises for long in a falling market | 23% |
| Volume | A move with many shares traded is more serious | 14% |
| Dividend season (our own) | Buyers come before the spring dividend, worth 6 to 9% of the price in 2013-2019, and leave after it | 13% |
| Volatility | Buy in a calm market, avoid a nervous one | 0%: the final tree never uses it |

The five factors come from our first system, a simple vote (+1, 0 or -1 each, equal weights). We had tested nine candidates in 126 groups
on 2013-2019 and kept the group with the best result in its worse half. The vote stays as a comparison.
The tree has at most four questions and at least 60 training days per answer: the best balanced accuracy among nine sizes on 2016-2019,
where each year is classified by a tree trained on the years before.

## Risk
- Planned loss of 1.5% per trade, costs included, to stay near 2% at worst. Not a guarantee: after an opening 7.5% below the stop, the loss would be about 2.7%.
- The stop is five average daily moves away, between 6% and 15%, checked at the close because the daily high and low are not reliable before 2019.
- Trading ends for good after a fall of 15% from the peak. A purchase never exceeds 10% of a normal day's volume. Target: 1% a month.

## Results
| | 2016-2019, tree | 2016-2019, vote | 2020-2026, tree | 2020-2026, vote | 2020-2026, buy and hold |
|---|---|---|---|---|---|
| Total return | -0.6% | +1.4% | **+18.2%** | +31.6% | +197.9% |
| Largest fall | -3.7% | -4.5% | **-5.6%** | -3.9% | -30.6% |
| Trades won | 9 of 19 | 2 of 5 | **16 of 27** | 8 of 8 | |
| Balanced accuracy (random: 33.3%) | 44.4% | | **38.0%** | | |

- **The tree is weaker than the simple vote.** It says "buy" on most days of 2020-2026 and trades more, so it pays more costs.
- **It does not beat doing nothing clever.** Putting the same 14.5% of the money in Sonatel and never selling would give +28.7%.
- **It barely classifies better than chance** on unseen days, and accuracy (26.2%) is far below always answering "wait" (66.1%).
- **The limits worked, the target was missed.** Four trades of 2020 ended at the stop, the worst lost 1.6%. Only 13 months out of 84 reached 1%.
- **Did each factor help?** On 2020-2026, training without volume (0.0%), strength (+8.8%) or index trend (+14.9%) is worse.
  The final tree does not confirm our dividend idea: it only uses the month to separate November and December.
  Without dividend season nothing changes (+18.2%); without volatility the result is better (+21.1%).

**Honesty about the unseen period.** Each system was frozen in a git commit, then run once on 2020-2026. We had already seen that period
with the vote when we built the tree. It was not used to choose the tree, but it is not a perfectly blind test. We did not go back to the better system after seeing the result.

Full reports in `step5_backtest/reports/`: `tree_train_report.md`, `tree_test_report.md`, and `train_report.md`, `test_report.md` for the vote.

## Limits
- We tried about 1,000 versions of the vote and nine sizes of the tree on 2013-2019. Results on those years are flattering for the vote.
- 27 trades in seven years is still few. The tree learned from 1,460 days, but neighbouring days look alike, so it knows less than it seems.
- The opening price equals the closing price on 89% of the training sessions, so an order "at the opening" is often at the price of the day.
- The 10% volume rule uses a normal day, not the real day, and does not apply to sales.
- The 1.3% cost per order is an assumption. The ex-dividend dates of 2015 and 2018 are estimated from the payment dates.
- One share, no interest on the cash that waits, dividends counted net of tax. The index repeats its previous value on 28 days.

## What we left out, and why
- Neural networks and forests of trees: too few independent days, and hard to explain.
- News: we did not have a dated archive for 2013-2026.
- Intraday stops: we only have daily prices.
- Trend, momentum, RSI and the last three daily changes: tested, weaker groups.

## AI log
AI assistants wrote most of the code. A second one reviewed the vote system as an examiner before we built the tree.

| Used AI for | What it got wrong | What we changed |
|---|---|---|
| Finding the data | It did not know the BFIN database | We gave the address and checked 186 doubtful days against it |
| Writing the download code | It kept a foreign data source from an earlier test | We removed it and kept BRVM sources only |
| First factor rules | It bet on a rebound after a fall in RSI, and on the stronger share | The 2013-2019 data showed the opposite; both votes were reversed |
| First selling rule | It sold as soon as the score reached 0, and costs took the profit | Selling now needs -0.4 |
| Risk rule | It planned a loss of exactly 2%, and one trade lost 2.4% | The plan is now 1.5% |
| Writing this page | It called all five factors useful and said the system protects the money | The review showed three factors have no signal alone, and that the low risk comes from small positions |
| Decision tree | It crashed when asked about a single evening | We fixed the bug, added a test and checked that no result changed |
