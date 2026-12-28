"""Does unusual volume confirm the last month?

Measure: change of the price over 20 sessions, or 0 when the volume is not above its usual level.
Vote: +1 when it is above 2%, -1 when it is below -2%.
"""
from step3_factors.rule import above_or_below


def measure(data):
    busy = data["volume"].rolling(20).median() > data["volume"].rolling(120).median()
    return data["total_close"].pct_change(20).where(busy, 0)


def vote(measure):
    return above_or_below(measure, -0.02, 0.02)
