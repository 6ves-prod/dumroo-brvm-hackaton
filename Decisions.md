# Decisions

## 1. Data
Options: Sikafinance, BFIN (official BRVM database).
Choice: Sikafinance as the base, BFIN to check doubtful days.
Why: BFIN has closing prices only and its index starts in 2016.
Cleaning: 120 false sessions removed, 9 corrected, 16 added, 1 volume fixed.
Limits: prices ignore dividends; the index repeats its last value on a few days.

## 2. Periods
Choice: 2013-2019 to build, 2020-2026 kept unseen until the final test.

## 3. Labels
Options: exact tops and bottoms, or the return over the next 10 sessions.
Choice: above +3% = buy, below -3% = sell, otherwise wait.
Why: exact tops are only known afterwards; 3% is just above our assumed 2.6% round-trip cost.

## 4. Candidate factors (five will be kept)
Last 3 daily changes, 200-day trend, 63-day momentum, RSI, volume, volatility,
strength against the index, index trend, dividend calendar (our own idea).