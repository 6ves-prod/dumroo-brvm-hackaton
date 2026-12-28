"""Step 5b. Backtest the decision tree. Use: python -m step5_backtest.tree_report train   (or test)"""
import sys

import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score

import config
from excel_file import save_excel
from step1_data.market_data import load_data
from step2_labels.labels import make_labels
from step3_factors.factors import all_votes
from step4_decision.tree import as_votes, classify
from step5_backtest.backtest import buy_and_hold, run_backtest, summary
from step5_backtest.report import FOLDER, draw, fee_test, period_returns, show, table, targets_table

PERIODS = {"train": (config.FIRST_TREE_DAY, config.TRAIN_END), "test": (config.TEST_START, config.TEST_END)}
CLASSES = ["buy", "wait", "sell"]


def add_reasons(trades, answers):
    """Write the path in the tree of the evening before each order. A stop keeps its own reason."""
    before = answers["reason"].shift(1)
    trades = trades.copy()
    trades["entry_reason"] = "tree: " + trades["entry_day"].map(before)
    from_tree = trades["exit_reason"].str.startswith("score")
    trades.loc[from_tree, "exit_reason"] = "tree: " + trades.loc[from_tree, "exit_day"].map(before)
    return trades


def without_each(data, start):
    """Train again without one factor: a lower result means that the factor was helping."""
    rows = []
    for name in config.FACTORS:
        answers = classify(data, start, [other for other in config.FACTORS if other != name])
        account, trades = run_backtest(data, as_votes(answers, data), start)
        result = summary(account["value"], trades)
        rows.append([name, show(result["total return"]), show(result["largest drawdown"]), len(trades)])
    return rows


def write_report(name):
    start, end = PERIODS[name]
    data = load_data(end)
    answers = classify(data, start)
    votes = as_votes(answers, data)
    account, trades = run_backtest(data, votes, start)
    trades = add_reasons(trades, answers)
    old_account, old_trades = run_backtest(data, all_votes(data)[config.FACTORS], start)
    accounts = {"Decision tree": account["value"], "Vote of the five factors": old_account["value"], "Buy and hold": buy_and_hold(data, start)}
    results = [summary(accounts["Decision tree"], trades), summary(accounts["Vote of the five factors"], old_trades), summary(accounts["Buy and hold"])]
    numbers = [[key] + [show(result[key]) if key in result and (key != "trades" or result[key]) else "" for result in results] for key in results[0]]
    invested = account["invested"].mean()
    numbers.append(["average share invested", show(invested), show(old_account["invested"].mean()), "+100.0%"])

    labels = make_labels(data["total_close"])["label"].loc[start:]
    signal = answers["signal"].reindex(labels.index)
    counts = pd.crosstab(signal, labels).reindex(index=CLASSES, columns=CLASSES, fill_value=0)
    months = period_returns(accounts["Decision tree"], "ME")
    years = pd.DataFrame({title: period_returns(values, "YE") for title, values in accounts.items()})
    parts = [
        f"# Decision tree report: {name} period, {account.index[0].date()} to {account.index[-1].date()}",
        f"Sonatel (SNTS), BRVM. Start: {config.CAPITAL:,} FCFA. Cost: {config.FEE:.1%} per order. Net dividends included. "
        "Each day is classified by a tree trained on earlier years only, and never after 2019.",
        "## Main numbers", table([""] + list(accounts), numbers),
        f"Putting {invested:.1%} of the money in Sonatel on the first day and never selling would give {show(invested * results[2]['total return'])}.",
        "## Was the tree right?",
        f"Accuracy: {accuracy_score(labels, signal):.1%}. Always answering \"wait\": {(labels == 'wait').mean():.1%}.\n"
        f"Balanced accuracy, where the three classes count the same: {balanced_accuracy_score(labels, signal):.1%}. At random: 33.3%.",
        table(["The tree said", "Really buy", "Really wait", "Really sell"], [[row] + list(counts.loc[row]) for row in CLASSES]),
        "## Targets and limits", targets_table(results[0], months),
        "## Profit by year", table(["Year"] + list(accounts), [[day.year] + [show(value) for value in row] for day, row in years.iterrows()]),
        "## Did each factor help?\nThe tree is trained again without one of them.",
        table(["Without", "Total return", "Largest drawdown", "Trades"], without_each(data, start)),
        "## If orders cost less or more", table(["Cost per order", "Total return"], fee_test(data, votes, start)),
        f"![Account](tree_{name}_chart.png)\n\nEvery trade and its path in the tree: `tree_{name}_trades.xlsx`.",
    ]
    draw(accounts, f"tree_{name}")
    save_excel(f"{FOLDER}/tree_{name}_trades.xlsx", {"trades": trades.set_index("entry_day"), "months": months.rename("profit").to_frame()})
    text = "\n\n".join(parts) + "\n"
    with open(f"{FOLDER}/tree_{name}_report.md", "w", encoding="utf-8") as file:
        file.write(text)
    return text


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in PERIODS:
        sys.exit(__doc__)
    print(write_report(sys.argv[1]))
