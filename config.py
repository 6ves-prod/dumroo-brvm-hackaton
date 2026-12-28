"""All the settings of the system, in one place."""

DATA_FILE = "data/brvm_data.xlsx"
SHEET = "sonatel_clean"

# Periods: build on the first, open the second only once.
TRAIN_START, TRAIN_END = "2013-01-01", "2019-12-31"
TEST_START, TEST_END = "2020-01-01", "2026-12-24"

# Labels (they look at the future: used to teach the tree and judge the factors, never to decide)
HORIZON = 10
LABEL_THRESHOLD = 0.03

# Vote, for comparison: the score is the average of five votes, from -1 to +1
BUY_SCORE = 0.4
SELL_SCORE = -0.4
# The five factors, read by the tree and by the vote
FACTORS = ["volume", "volatility", "strength", "index_trend", "dividend_season"]

# Decision tree: chosen by step5_backtest/select_tree.py on 2013-2019
TREE_DEPTH = 4            # questions asked at most before the answer
TREE_LEAF = 60            # training days needed behind each answer
FIRST_TREE_DAY = "2016-01-01"  # earlier, there are too few days to learn from

# Money and risk
CAPITAL = 10_000_000      # FCFA
FEE = 0.013               # assumed cost of one order, 2.6% for a round trip
MAX_LOSS_TRADE = 0.02     # limit we aim at for one trade; a fall overnight can exceed it
RISK_PER_TRADE = 0.015    # planned loss: lower, because the price can open below the stop
STOP_MOVES = 5            # stop distance, in average daily moves
MIN_STOP, MAX_STOP = 0.06, 0.15
MAX_LOSS_TOTAL = 0.15     # stop trading for good after this fall from the peak
MAX_VOLUME_SHARE = 0.10   # never buy more than 10% of a normal day's volume
MONTHLY_TARGET = 0.01

# Net dividends per share, on the first day without the right to the dividend.
# Amounts are divided by 10 for the share split of October 2026.
DIVIDENDS = {
    "2013-04-29": 135.0,
    "2014-05-02": 139.2,
    "2015-04-29": 144.0,  # date estimated: two sessions before payment
    "2016-05-06": 150.0,
    "2017-05-11": 150.0,
    "2018-05-08": 150.0,  # date estimated: two sessions before payment
    "2019-05-10": 150.0,
    "2020-05-18": 122.5,
    "2021-05-12": 122.5,
    "2022-05-16": 140.0,
    "2023-05-15": 150.0,
    "2024-05-15": 157.5,
    "2025-05-20": 165.5,
    "2026-05-22": 174.0,
}
