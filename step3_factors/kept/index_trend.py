"""Is the whole market going up or down?

Measure: distance between the index and its average of the last 200 sessions.
Vote: +1 when it is more than 2% above, -1 when it is more than 2% below.
"""
from step3_factors.rule import above_or_below


def measure(data):
    return data["index_close"] / data["index_close"].rolling(200).mean() - 1


def vote(measure):
    return above_or_below(measure, -0.02, 0.02)
