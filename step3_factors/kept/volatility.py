"""Is the market calm or nervous?

Measure: average daily move of the last month, divided by its usual level (1 = normal).
Vote: +1 when it is below 0.8 (calm), -1 when it is above 1.25 (nervous).
"""
from step3_factors.rule import above_or_below


def measure(data):
    move = data["total_close"].pct_change().abs().rolling(20).mean()
    return move / move.rolling(250).median()


def vote(measure):
    return -above_or_below(measure, 0.8, 1.25)
