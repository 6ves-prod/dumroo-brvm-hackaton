"""Is the yearly dividend coming, or already paid? (our own idea)

Measure: the month, from 1 to 12.
Vote: +1 from February to April, -1 in May and June.
"""
import pandas as pd


def measure(data):
    return pd.Series(data.index.month, index=data.index)


def vote(measure):
    return measure.isin([2, 3, 4]).astype(int) - measure.isin([5, 6]).astype(int)
