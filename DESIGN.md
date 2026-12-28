# Design, limits and AI log

## The decision
Each factor votes +1, 0 or -1 with the closing prices of the day. The score is the average of the five votes.
Buy from +0.4 and sell from -0.4: with a cost of 2.6% for a round trip, a weak change of opinion is not worth an order.
The order is placed after the signal and filled at the next opening. The votes never use a later price.

| Factor | Our idea | 10 sessions after +1 | after -1 | What the data says |
|---|---|---|---|---|
| Strength against the index | When Sonatel falls far behind the BRVM Composite, it tends to catch up | +3.8% | -0.7% | Useful |
| Index trend | One share rarely rises for long in a falling market | +0.6% | -0.2% | Weak |
| Dividend season (our own) | Buyers come before the spring dividend, worth 6 to 9% of the price in 2013-2019, and leave after it | +0.7% | +0.7% | No signal alone |
| Volume | A move with many shares traded is more serious | -0.1% | -0.2% | No signal alone |
| Volatility | Buy in a calm market, avoid a nervous one | -0.3% | +0.5% | Slightly wrong |

These are average returns on 2013-2019, dividends included, saved in `step5_backtest/factors_2013_2019.csv`.
We compared nine candidates and all 126 groups of five. We kept the group with the best result in its *worse* half
(2013-2016 or 2017-2019), to avoid a group that was lucky once. We kept this rule even for the factors that look weak alone.

## Risk
- Planned loss of 1.5% per trade, costs included, to stay near 2% at worst. This is not a guarantee: after an opening
  7.5% below the stop, the loss would be about 2.7%.
- The stop is five average daily moves away, between 6% and 15%. It is checked at the close, because the daily high and low are not reliable before 2019.
- Trading ends for good after a fall of 15% from the peak.
- A purchase never exceeds 10% of a normal day's volume. Target: 1% a month.

## Results
We chose the rules on 2013-2019, saved them in a git commit, then ran 2020-2026 once. Nothing was changed after that.

| | 2013-2019 (training) | 2020-2026 (unseen) |
|---|---|---|
| Our system: total return / per year | +9.3% / +1.3% | +31.6% / +4.0% |
| Our system: largest fall | -7.4% | -3.9% |
| Trades won | 5 out of 10 | 8 out of 8 |
| Buy and hold: total return / largest fall | +90.1% / -26.7% | +197.9% / -30.6% |
| Small buy and hold: total return / largest fall | +6.3% / -4.0% | +23.8% / -6.3% |
| Months at 1% or more | 8 out of 84 | 14 out of 84 |

- **Buy and hold earns far more.** Our falls are smaller mostly because only 7% to 12% of the money is invested on average.
  "Small buy and hold" invests that same share: against it, the system earned a little more in both periods, but fell more in training.
- **The target of 1% a month is missed.** Each position is at most about 17% of the money, because of the 1.5% risk rule.
- **Eight wins out of eight is not proof of skill.** Sonatel tripled with its dividends, and one trade (August 2025 to October 2026) made 47% of the profit.
  About 10 points come from dividends: without them, the same trades earn 21.6% and win 7 times out of 8.
- **The loss rule was not tested on 2020-2026.** No trade reached its stop, so we do not know how it works in a real fall of that period.
- **Did each factor help?** On the unseen period, removing volume (+28.4%) or index trend (+25.5%) lowers the profit.
  Removing strength (+32.8%), volatility (+34.5%) or dividend season (+40.8%) raises it. Our own idea, dividend season,
  helped in training and not afterwards. No factor except index trend helped in both periods.

The closing price and volume of all 16 trading days used in 2020-2026 match BFIN, the official BRVM database.

Full reports: `step5_backtest/reports/train_report.md` and `step5_backtest/reports/test_report.md`.

## Limits
- We tried about 1,000 combinations of rules and factors on 2013-2019. The training result is therefore flattering.
- Only 18 trades in fourteen years: too few to be sure of anything.
- The opening price equals the closing price on 89% of the training sessions, so an order "at the opening" is often at the price of the day.
- The 10% volume rule uses a normal day, not the real day, and does not apply to sales. On 2014-11-14 the system sells 845 shares when 150 were traded.
- The 1.3% cost per order is an assumption. The ex-dividend dates of 2015 and 2018 are estimated from the payment dates.
- Our data starts in 2013: index trend cannot vote before October 2013, nor volatility before February 2014.
- One share, no interest on the cash that waits, dividends counted net of tax. The index repeats its previous value on 28 days.

## What we left out, and why
- Neural networks: too few trades to train one, and hard to explain.
- News: we did not have a dated archive for 2013-2026.
- Intraday stops: we only have daily prices.
- Trend, momentum, RSI and the last three daily changes: tested, weaker groups.

## AI log
AI assistants wrote most of the code. A second one reviewed it as an examiner before the final test.

| Used AI for | What it got wrong | What we changed |
|---|---|---|
| Finding the data | It did not know the BFIN database | We gave the address and checked 186 doubtful days against it |
| Writing the download code | It kept a foreign data source from an earlier test | We removed it and kept BRVM sources only |
| First factor rules | It bet on a rebound after a fall in RSI, and on the stronger share | The 2013-2019 data showed the opposite; both votes were reversed |
| First selling rule | It sold as soon as the score reached 0, and costs took the profit | Selling now needs -0.4 |
| Risk rule | It planned a loss of exactly 2%, and one trade lost 2.4% | The plan is now 1.5% |
| Writing this page | It called all five factors useful and said the system protects the money | The review showed three factors have no signal alone, and that the low risk comes from small positions |
