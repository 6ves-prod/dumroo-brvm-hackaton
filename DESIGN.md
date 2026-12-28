# Design, limits and AI log

**Decision.** Every evening a decision tree classifies the day as buy, wait or sell from five factors, and the order is filled
at the next opening. It learned from labelled days: buy when the price is more than 3% higher 10 sessions later, sell when
more than 3% lower, otherwise wait. We chose a tree because each answer can be read: `step4_decision/tree.png`.

| Factor | Why we picked it | What the final tree does with it | Weight |
|---|---|---|---|
| Strength against the index | A share far behind its market may catch up | Buys when Sonatel is 4.7 points late | 49% |
| Index trend | One share rarely rises alone | Stays out when the index is far below its average | 23% |
| Volume | A move with many shares is more serious | **The opposite: sells** a rise on high volume | 14% |
| Dividend season (our own) | Buyers come before the spring dividend | **Not our idea:** only sells in November and December | 13% |
| Volatility | Buy in a calm market | Never used | 0% |

A weight says how much the tree used a factor to learn, not that it is useful. The largest "buy" answer, 61% of the learning
weight, is almost a coin toss: 35.4% buy against 34.5% wait. This is why the tree says "buy" on 82% of the days of 2020-2026.

**Risk.** We plan to lose 1.5% per trade, costs included, to stay near 2%. The stop is 6 to 15% below the price, checked at the close.
Trading ends after a fall of 15%. An order never exceeds 10% of a normal day's volume. Target: 1% a month.

| Costs included | Tree 2016-2019 | Vote 2016-2019 | Tree 2020-2026 | Vote 2020-2026 | Buy and hold 2020-2026 |
|---|---|---|---|---|---|
| Total return | -0.6% | +1.4% | **+18.2%** | +31.6% | +197.9% |
| Largest fall | -3.7% | -4.5% | **-5.6%** | -3.9% | -30.6% |
| Trades won | 9 of 19 | 2 of 5 | **16 of 27** | 8 of 8 | |

- **The tree is weaker than our first system**, a vote of the same factors with equal weights, and than keeping the same 14.5% of the money in Sonatel (+28.7%).
- **It is barely better than chance:** balanced accuracy of 38.0% on 2020-2026, against 33.3% at random.
- **The target was missed:** 13 months out of 84 reached 1%. The stop worked four times and the worst trade lost 1.6%. The 15% limit was never reached, so it is untested.
- **Did each factor help on 2020-2026?** Without volume the return is 0.0%, without strength +8.8%, without index trend +14.9%: these three helped. Without dividend season it is the same, without volatility it is better (+21.1%).

**Limits.** We froze the tree in a git commit, then ran 2020-2026 once. We had already seen that period with the vote, so the test is not perfectly
blind. 2016-2019 is flattering for both systems: we chose the size of the tree among nine on those years, and the five factors among 126 groups
on 2013-2019, for the vote. 27 trades are few. The 1.3% cost per order is an assumption. Other limits: `Decisions.md`, section 9.

**Left out.** Neural networks and forests: too few independent days, hard to explain. News: no dated archive. Stops during the day: only daily prices.
Trend, momentum, RSI and the last three changes: tested, weaker groups.

**AI log.** AI assistants wrote most of the code. A second one examined both systems and recomputed the results.

| AI was used for | What it got wrong | What we changed |
|---|---|---|
| Finding the data | It did not know BFIN, the official database | We checked 186 doubtful days against it |
| Factor rules | It bet the wrong way on RSI and strength | 2013-2019 showed the opposite: both were reversed |
| Risk rule | It planned a loss of 2%, and one trade lost 2.4% | The plan is now 1.5% |
| This page | It presented our ideas as if the tree followed them | The table above says what the tree really does |
