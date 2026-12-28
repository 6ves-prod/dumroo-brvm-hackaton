"""Replay the past day by day: decide in the evening, trade at the next opening."""
import pandas as pd

import config
from step4_decision import engine


def run_backtest(data, votes, start):
    """Return the daily account (value, share invested) and the list of trades."""
    distances, volumes = engine.stop_distance(data["close"]), engine.usual_volume(data["volume"])
    cash, shares, stop, peak = config.CAPITAL, 0, 0.0, config.CAPITAL
    order, reason, halted, trade = "wait", "", False, None
    account, trades = {}, []

    def close_trade(day, price, why):
        nonlocal cash, shares
        cash += shares * price * (1 - config.FEE)
        profit = cash - trade["cash_before"]
        trades.append({**trade, "exit_day": day, "exit_price": price, "exit_reason": why,
                       "profit": profit, "profit_pct": profit / trade["cash_before"]})
        shares = 0

    for day, row in data.loc[start:].iterrows():
        # 1. Morning: the dividend goes to whoever held the share the evening before.
        cash += shares * row["dividend"]
        stop -= row["dividend"]

        # 2. Opening: carry out the order decided the evening before.
        if order == "sell":
            close_trade(day, row["open"], reason)
        elif order == "buy":
            size = engine.position_size(cash, row["open"], distance, normal_volume)
            if size > 0:
                trade = {"entry_day": day, "entry_price": row["open"], "shares": size,
                         "entry_reason": reason, "cash_before": cash}
                cash -= size * row["open"] * (1 + config.FEE)
                shares, stop = size, row["open"] * (1 - distance)

        # 3. Evening: value the account, check the overall limit, decide for tomorrow.
        value = cash + shares * row["close"]
        account[day] = {"value": value, "invested": shares * row["close"] / value}
        peak = max(peak, value)
        order, reason = engine.decide(votes.loc[day].to_dict(), shares > 0, row["close"], stop)
        if value <= peak * (1 - config.MAX_LOSS_TOTAL):
            halted = True
        if halted:
            order, reason = ("sell", "overall loss limit") if shares else ("wait", "")
        distance, normal_volume = distances[day], volumes[day]

    if shares:
        close_trade(day, row["close"], "end of the period")
        account[day] = {"value": cash, "invested": 0.0}
    return pd.DataFrame(account).T, pd.DataFrame(trades)


def buy_and_hold(data, start):
    """Reference: buy on the first day, keep the shares and the dividends."""
    period = data.loc[start:]
    first_price = period["open"].iloc[0]
    shares = int(config.CAPITAL / (first_price * (1 + config.FEE)))
    cash = config.CAPITAL - shares * first_price * (1 + config.FEE)
    dividends = period["dividend"].copy()
    dividends.iloc[0] = 0
    value = cash + shares * (period["close"] + dividends.cumsum())
    value.iloc[-1] -= shares * period["close"].iloc[-1] * config.FEE
    return value


def summary(values, trades=()):
    """The numbers asked by the jury."""
    growth = values.iloc[-1] / config.CAPITAL
    years = len(values) / 249
    peak = values.cummax().clip(lower=config.CAPITAL)
    result = {
        "total return": growth - 1,
        "yearly return": growth ** (1 / years) - 1,
        "largest drawdown": (values / peak - 1).min(),
        "trades": len(trades),
    }
    if len(trades):
        wins, losses = trades.loc[trades["profit"] > 0, "profit"], trades.loc[trades["profit"] <= 0, "profit"]
        result["win rate"] = len(wins) / len(trades)
        result["average win"] = wins.mean() / config.CAPITAL if len(wins) else 0.0
        result["average loss"] = losses.mean() / config.CAPITAL if len(losses) else 0.0
        result["worst trade"] = trades["profit_pct"].min()
    return result
