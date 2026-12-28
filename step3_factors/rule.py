"""The rule shared by the factors: turn a measure into a vote."""


def above_or_below(measure, low, high):
    """+1 above high, -1 below low, 0 between them or when there is no value yet."""
    return (measure > high).astype(int) - (measure < low).astype(int)
