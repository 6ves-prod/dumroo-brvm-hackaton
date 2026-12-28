"""Did Sonatel rise or fall over three months?

Measure: change over 63 sessions.
Vote: +1 above 5%, -1 below -5%.
"""
from step3_factors.rule import above_or_below


def measure(data):
    return data["total_close"].pct_change(63)


def vote(measure):
    return above_or_below(measure, -0.05, 0.05)
