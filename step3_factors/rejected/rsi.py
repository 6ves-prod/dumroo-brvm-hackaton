"""Were there more rises than falls lately? (relative strength index)

Measure: from 0 (only falls) to 100 (only rises) over 14 sessions.
Vote: +1 above 70, -1 below 30: in a slow market, a strong move tends to go on.
"""
from step3_factors.rule import above_or_below


def measure(data):
    change = data["total_close"].diff()
    gain = change.clip(lower=0).rolling(14).mean()
    loss = -change.clip(upper=0).rolling(14).mean()
    return 100 * gain / (gain + loss)


def vote(measure):
    return above_or_below(measure, 30, 70)
