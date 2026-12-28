"""Nine candidate factors. Each one votes +1 (buy), 0 (neutral) or -1 (sell)."""
import pandas as pd


def vote(value, low, high):
    """+1 above high, -1 below low, 0 between them or when there is no value yet."""
    return (value > high).astype(int) - (value < low).astype(int)


def last_changes(data):
    """The last three daily changes added together."""
    return vote(data["total_close"].pct_change(3), -0.02, 0.02)


def trend(data):
    """Price against its average of the last 200 sessions."""
    average = data["total_close"].rolling(200).mean()
    return vote(data["total_close"] / average - 1, -0.02, 0.02)


def momentum(data):
    """Return over the last three months (63 sessions)."""
    return vote(data["total_close"].pct_change(63), -0.05, 0.05)


def rsi(data):
    """Relative strength index: in a slow market, a strong rise tends to go on."""
    change = data["total_close"].diff()
    gain = change.clip(lower=0).rolling(14).mean()
    loss = -change.clip(upper=0).rolling(14).mean()
    return vote(100 * gain / (gain + loss), 30, 70)


def volume(data):
    """Unusual volume confirms the direction of the last month."""
    busy = data["volume"].rolling(20).median() > data["volume"].rolling(120).median()
    return vote(data["total_close"].pct_change(20), -0.02, 0.02) * busy.astype(int)


def volatility(data):
    """Calm market is good, nervous market is bad."""
    move = data["total_close"].pct_change().abs().rolling(20).mean()
    return -vote(move / move.rolling(250).median(), 0.8, 1.25)


def strength(data):
    """Sonatel against the index over 63 sessions: buy when it is late, sell when ahead."""
    gap = data["total_close"].pct_change(63) - data["index_close"].pct_change(63)
    return -vote(gap, -0.05, 0.05)


def index_trend(data):
    """The whole market against its average of the last 200 sessions."""
    average = data["index_close"].rolling(200).mean()
    return vote(data["index_close"] / average - 1, -0.02, 0.02)


def dividend_season(data):
    """Our own factor: buyers come before the yearly dividend and leave after it."""
    month = pd.Series(data.index.month, index=data.index)
    return month.isin([2, 3, 4]).astype(int) - month.isin([5, 6]).astype(int)


CANDIDATES = {
    "last_changes": last_changes,
    "trend": trend,
    "momentum": momentum,
    "rsi": rsi,
    "volume": volume,
    "volatility": volatility,
    "strength": strength,
    "index_trend": index_trend,
    "dividend_season": dividend_season,
}


def all_votes(data):
    return pd.DataFrame({name: rule(data) for name, rule in CANDIDATES.items()})
