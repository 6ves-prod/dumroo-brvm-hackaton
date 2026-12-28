"""Step 5b. Write the backtest report. Use: python -m step5_backtest.report train   (or test)"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import config
from excel_file import save_excel
from step1_data.market_data import load_data
from step3_factors.factors import all_votes
from step5_backtest.backtest import buy_and_hold, run_backtest, summary

FOLDER = "step5_backtest/reports"
# One colour per system, the same in the charts, the slides and the site.
COLORS = {"Decision tree": "#2b4c9b", "Vote of the five factors": "#8ba3d6", "Our system": "#8ba3d6", "Buy and hold": "#5f6b80"}
PERIODS = {"train": (config.TRAIN_START, config.TRAIN_END), "test": (config.TEST_START, config.TEST_END)}


def show(value):
    return f"{value:.0f}" if isinstance(value, int) else f"{value:+.1%}"


def table(titles, rows):
    lines = ["| " + " | ".join(titles) + " |", "|" + "---|" * len(titles)]
    return "\n".join(lines + ["| " + " | ".join(map(str, row)) + " |" for row in rows])


def period_returns(values, rule):
    """Profit of each year ('YE') or month ('ME')."""
    ends = values.resample(rule).last()
    return ends / ends.shift(1).fillna(config.CAPITAL) - 1


def remove_one(data, votes, start):
    """Silence each factor in turn: a lower result means that the factor was helping."""
    rows = []
    for name in votes:
        account, trades = run_backtest(data, votes.assign(**{name: 0}), start)
        result = summary(account["value"], trades)
        rows.append([name, show(result["total return"]), show(result["largest drawdown"]), len(trades)])
    return rows


def large_orders(data, trades):
    """Count the orders bigger than all the shares really traded that day."""
    if trades.empty:
        return 0
    sides = [(trades["shares"] > data["volume"].reindex(trades[day]).to_numpy()).sum() for day in ("entry_day", "exit_day")]
    return int(sum(sides))


def fee_test(data, votes, start):
    """Same rules with cheaper and dearer orders."""
    rows, usual = [], config.FEE
    for fee in (0.006, usual, 0.02):
        config.FEE = fee
        account, trades = run_backtest(data, votes, start)
        rows.append([f"{fee:.1%}", show(summary(account["value"], trades)["total return"])])
    config.FEE = usual
    return rows


def targets_table(ours, months):
    worst = ours.get("worst trade", 0.0)
    return table(["Target or limit", "Result", ""], [
        [f"Profit of {config.MONTHLY_TARGET:.0%} a month", f"{(months >= config.MONTHLY_TARGET).sum()} months out of {len(months)}, "
         f"average {months.mean():+.2%} a month", "reached" if months.mean() >= config.MONTHLY_TARGET else "missed"],
        [f"Loss of {config.MAX_LOSS_TRADE:.0%} at most per trade", f"worst {worst:+.1%}",
         "not tested: no losing trade" if worst >= 0 else "respected" if worst >= -config.MAX_LOSS_TRADE else "exceeded"],
        [f"Fall of {config.MAX_LOSS_TOTAL:.0%} at most overall", f"largest {ours['largest drawdown']:+.1%}",
         "respected" if ours["largest drawdown"] >= -config.MAX_LOSS_TOTAL else "exceeded"],
    ])


def draw(accounts, name):
    figure, (top, bottom) = plt.subplots(2, 1, figsize=(10, 7), sharex=True, height_ratios=[2, 1])
    for label, series in accounts.items():
        top.plot(series / 1e6, label=label, color=COLORS[label])
        bottom.plot((series / series.cummax() - 1) * 100, label=label, color=COLORS[label])
    top.set_ylabel("Account, million FCFA")
    bottom.set_ylabel("Fall from the peak, %")
    top.legend()
    figure.tight_layout()
    figure.savefig(f"{FOLDER}/{name}_chart.png", dpi=130)
    plt.close(figure)


def write_report(name):
    start, end = PERIODS[name]
    data = load_data(end)
    votes = all_votes(data)[config.FACTORS]
    account, trades = run_backtest(data, votes, start)
    values, reference = account["value"], buy_and_hold(data, start)
    invested = account["invested"].mean()
    same_risk = config.CAPITAL * (1 - invested) + reference * invested
    ours, held, small = summary(values, trades), summary(reference), summary(same_risk)
    months = period_returns(values, "ME")

    numbers = [[key, show(value)] + [show(other[key]) if key in other and key != "trades" else "" for other in (held, small)]
               for key, value in ours.items()]
    numbers.append(["average share invested", show(invested), "+100.0%", f"{show(invested)} at the start"])
    years = zip(period_returns(values, "YE").items(), period_returns(reference, "YE"))
    parts = [
        f"# Backtest report: {name} period, {values.index[0].date()} to {values.index[-1].date()}",
        f"Sonatel (SNTS), BRVM. Start: {config.CAPITAL:,} FCFA. Cost: {config.FEE:.1%} per order. "
        "Net dividends included in every column.",
        "## Main numbers", table(["", "Our system", "Buy and hold", "Small buy and hold"], numbers),
        "Small buy and hold: on the first day it puts our average share in Sonatel, keeps it, and leaves the rest in cash.\n\n"
        f"Orders bigger than the volume really traded that day: {large_orders(data, trades)} out of {2 * len(trades)}. "
        "In real life they would take several days.",
        "## Targets and limits", targets_table(ours, months),
        "## Profit by year", table(["Year", "Our system", "Buy and hold"],
                                   [[day.year, show(ours_year), show(held_year)] for (day, ours_year), held_year in years]),
        f"## Did each factor help?\nAll five factors: {show(ours['total return'])}. The table shows the result without one of them.",
        table(["Without", "Total return", "Largest drawdown", "Trades"], remove_one(data, votes, start)),
        "## If orders cost less or more", table(["Cost per order", "Total return"], fee_test(data, votes, start)),
        f"![Account]({name}_chart.png)\n\nEvery trade and its reason: `{name}_trades.xlsx` or `{name}_trades.csv`. Every month: `{name}_months.csv`.",
    ]
    draw({"Our system": values, "Buy and hold": reference}, name)
    trades.to_csv(f"{FOLDER}/{name}_trades.csv", index=False, float_format="%.4f")
    months.round(5).rename("profit").to_csv(f"{FOLDER}/{name}_months.csv", index_label="month")
    save_excel(f"{FOLDER}/{name}_trades.xlsx", {"trades": trades.set_index("entry_day"), "months": months.rename("profit").to_frame()})
    text = "\n\n".join(parts) + "\n"
    with open(f"{FOLDER}/{name}_report.md", "w", encoding="utf-8") as file:
        file.write(text)
    return text


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in PERIODS:
        sys.exit(__doc__)
    print(write_report(sys.argv[1]))
