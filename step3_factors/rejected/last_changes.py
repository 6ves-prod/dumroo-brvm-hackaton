"""Did the price just move?

Measure: change over the last three sessions.
Vote: +1 above 2%, -1 below -2%.
"""
from step3_factors.rule import above_or_below


def measure(data):
    return data["total_close"].pct_change(3)


def vote(measure):
    return above_or_below(measure, -0.02, 0.02)
