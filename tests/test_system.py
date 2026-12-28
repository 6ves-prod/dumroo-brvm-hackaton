"""Checks on made-up prices, so they run without the Excel file."""
import numpy as np
import pandas as pd
import pytest

import config
from step1_data.market_data import add_dividends
from step2_labels.labels import make_labels
from step3_factors.factors import all_votes
from step4_decision import engine
from step4_decision.tree import classify, train_tree
from step5_backtest.backtest import buy_and_hold, run_backtest


@pytest.fixture
def market():
    days = pd.bdate_range("2013-01-02", periods=700)
    moves = np.random.default_rng(1).normal(0.0005, 0.015, len(days))
    close = pd.Series(1000 * np.cumprod(1 + moves), index=days)
    table = pd.DataFrame({"open": close.shift(1).fillna(1000), "close": close,
                          "volume": 100_000, "index_close": 100.0 + np.arange(len(days)) / 10})
    return add_dividends(table)


def fixed_votes(market, value):
    return pd.DataFrame(value, index=market.index, columns=config.FACTORS)


def flat_market(prices):
    days = pd.bdate_range("2013-06-03", periods=len(prices))
    return pd.DataFrame({"open": prices, "close": prices, "volume": 10_000_000, "dividend": 0.0}, index=days, dtype=float)


def test_votes_never_use_the_future(market):
    whole = all_votes(market)
    for size in (150, 400, 650):
        pd.testing.assert_frame_equal(all_votes(market.iloc[:size]), whole.iloc[:size])


def test_last_days_have_no_label(market):
    assert len(make_labels(market["total_close"])) == len(market) - config.HORIZON


def test_decisions():
    good, bad = dict.fromkeys(config.FACTORS, 1), dict.fromkeys(config.FACTORS, -1)
    assert engine.decide(good, False, 100, 0)[0] == "buy"
    assert engine.decide(good, True, 100, 90)[0] == "wait"
    assert engine.decide(bad, True, 100, 90)[0] == "sell"
    assert engine.decide(good, True, 90, 90) == ("sell", "stop: close 90 at or below 90")


def test_planned_loss_includes_the_fees():
    size = engine.position_size(10_000_000, 1000, 0.10, 1e9)
    assert size * 1000 * (0.10 + 2 * config.FEE) <= 10_000_000 * config.RISK_PER_TRADE


def test_small_market_limits_the_size():
    assert engine.position_size(10_000_000, 1000, 0.10, 500) == 50


def test_order_is_filled_at_the_next_opening(market):
    _, trades = run_backtest(market, fixed_votes(market, 1), "2013-06-03")
    evening = market.index[market.index >= "2013-06-03"][0]
    morning = market.index[market.index.get_loc(evening) + 1]
    assert trades.loc[0, "entry_day"] == morning
    assert trades.loc[0, "entry_price"] == market.loc[morning, "open"]


def test_profit_of_the_trades_explains_the_account(market):
    account, trades = run_backtest(market, fixed_votes(market, 1), "2013-06-03")
    assert account["value"].iloc[-1] == pytest.approx(config.CAPITAL + trades["profit"].sum())


def test_only_the_holder_of_the_evening_before_gets_the_dividend():
    data = flat_market([1000.0] * 40)
    data.iloc[30, data.columns.get_loc("dividend")] = 50.0
    votes = fixed_votes(data, 0)
    votes.iloc[28] = 1
    held = run_backtest(data, votes, data.index[0])[1]
    votes = fixed_votes(data, 0)
    votes.iloc[29] = 1
    late = run_backtest(data, votes, data.index[0])[1]
    assert held.loc[0, "profit"] - late.loc[0, "profit"] == pytest.approx(held.loc[0, "shares"] * 50)


def test_a_fall_overnight_is_sold_at_the_next_opening():
    data = flat_market([1000.0] * 25 + [850.0, 800.0] + [800.0] * 5)
    votes = fixed_votes(data, 0)
    votes.iloc[20] = 1
    _, trades = run_backtest(data, votes, data.index[0])
    assert trades.loc[0, "exit_price"] == 800.0
    assert trades.loc[0, "exit_reason"].startswith("stop")


def test_trading_stops_after_the_overall_loss(monkeypatch):
    monkeypatch.setattr(config, "MAX_LOSS_TOTAL", 0.01)
    data = flat_market([1000.0] * 25 + [800.0] * 25)
    _, trades = run_backtest(data, fixed_votes(data, 1), data.index[0])
    assert len(trades) == 1 and trades.loc[0, "exit_reason"] == "overall loss limit"


def test_buy_and_hold_pays_both_fees():
    value = buy_and_hold(flat_market([1000.0] * 10), "2013-01-01")
    assert value.iloc[-1] / config.CAPITAL == pytest.approx((1 - config.FEE) / (1 + config.FEE), abs=1e-3)


def test_tree_never_uses_the_future(market):
    whole = classify(market, "2015-01-01")
    short = classify(market.loc[:"2015-06-30"], "2015-01-01")
    pd.testing.assert_frame_equal(short, whole.loc[:"2015-06-30"])


def test_tree_ignores_prices_after_its_last_training_day(market):
    changed = market.copy()
    changed.loc["2015-01-01":, "total_close"] *= 3
    trees = [train_tree(data, "2014-12-31", config.FACTORS, 3, 30).tree_ for data in (market, changed)]
    np.testing.assert_array_equal(trees[0].threshold, trees[1].threshold)


def test_tree_can_classify_a_single_evening(market):
    evening = market.loc[:"2015-06-30"]
    assert len(classify(evening, "2015-06-30")) == 1
