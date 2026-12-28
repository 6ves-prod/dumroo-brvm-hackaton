# Decisions

## 1. Data
Options: Sikafinance, BFIN (official BRVM database).
Choice: Sikafinance as the base, BFIN to check doubtful days.
Why: BFIN has closing prices only and its index starts in 2016.
Cleaning: 120 false sessions removed, 9 corrected, 16 added, 1 volume fixed.
Limits: prices ignore dividends; the index repeats its last value on a few days.

## 2. Periods
Choice: 2013-2019 to build. 2020-2026 was cleaned like the rest, but no rule was chosen or tested on it.

## 3. Labels
Options: exact tops and bottoms, or the return over the next 10 sessions.
Choice: above +3% = buy, below -3% = sell, otherwise wait.
Why: exact tops are only known afterwards; 3% is just above our assumed 2.6% round-trip cost.

## 4. Candidate factors (five will be kept)
Last 3 daily changes, 200-day trend, 63-day momentum, RSI, volume, volatility,
strength against the index, index trend, dividend calendar (our own idea).

## 5. Factors kept
Options: 126 groups of five among the nine candidates, tested on 2013-2019 only.
Choice: volume, volatility, strength against the index, index trend, dividend season.
Why: best result in the worse of the two halves (2013-2016 and 2017-2019).
Changed on the way: the RSI and strength votes were reversed, because 2013-2019 showed the opposite of our first idea.

## 6. Decision and risk
Options: sell at a score of 0, -0.2 or -0.4; plan a loss of 2% or 1.5% per trade.
Choice: buy at +0.4, sell at -0.4, plan 1.5% to stay near 2% at worst.
Why: selling at 0 lost its profit in costs, and a plan of 2% let one trade lose 2.4%.

## 7. Dividends
Options: ignore them, or add them.
Choice: add the net dividends, for our system and for buy and hold.
Why: they were worth 6 to 9% of the price each year in 2013-2019.
