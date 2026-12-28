"""Turn the votes into a decision, and the decision into a number of shares."""
import config


def explain(votes):
    """Write the vote of each factor, for example 'trend +1, rsi 0'."""
    return ", ".join(f"{name} {int(value):+d}" if value else f"{name} 0" for name, value in votes.items())


def decide(votes, holding, close, stop):
    """Return the action for the next session and its reason."""
    score = sum(votes.values()) / len(votes)
    if holding and close <= stop:
        return "sell", f"stop: close {close:.0f} at or below {stop:.0f}"
    if holding and score <= config.SELL_SCORE:
        return "sell", f"score {score:+.1f}: {explain(votes)}"
    if not holding and score >= config.BUY_SCORE:
        return "buy", f"score {score:+.1f}: {explain(votes)}"
    return "wait", ""


def stop_distance(close):
    """For each day: a nervous share needs a wider stop, within fixed limits."""
    daily_move = close.pct_change().abs().rolling(20).mean()
    distance = (config.STOP_MOVES * daily_move).clip(config.MIN_STOP, config.MAX_STOP)
    return distance.where(daily_move > 0, config.MAX_STOP)


def usual_volume(volume):
    """For each day: the volume of a normal day in the last month."""
    return volume.rolling(20).median().fillna(0)


def position_size(cash, price, distance, normal_volume):
    """Number of shares: limited by the risk, by the cash and by the market volume."""
    loss_per_share = price * (distance + 2 * config.FEE)
    by_risk = cash * config.RISK_PER_TRADE / loss_per_share
    by_cash = cash / (price * (1 + config.FEE))
    by_volume = normal_volume * config.MAX_VOLUME_SHARE
    return int(min(by_risk, by_cash, by_volume))
