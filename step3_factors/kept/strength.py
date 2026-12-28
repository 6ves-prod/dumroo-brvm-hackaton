"""Is Sonatel late or ahead of its market?

Measure: change of Sonatel over 63 sessions, minus the change of the index.
Vote: +1 when Sonatel is more than 5 points late, -1 when it is more than 5 points ahead.
"""
from step3_factors.rule import above_or_below


def measure(data):
    return data["total_close"].pct_change(63) - data["index_close"].pct_change(63)


def vote(measure):
    return -above_or_below(measure, -0.05, 0.05)
