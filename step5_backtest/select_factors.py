"""Step 5a. Compare the nine candidates and every group of five, on 2013-2019 only."""
from itertools import combinations

import pandas as pd

import config
from step1_data.market_data import load_data
from step2_labels.labels import make_labels
from step3_factors.factors import all_votes
from step5_backtest.backtest import run_backtest, summary

MIDDLE = "2016-12-31"


def judge_alone(votes, labels):
    """What happened in the 10 sessions after each vote, and how often it was right."""
    rows = {}
    for name in votes:
        vote = votes[name].reindex(labels.index)
        after = labels["future_return"].groupby(vote).mean()
        rows[name] = {
            "days +1": (vote == 1).sum(),
            "days -1": (vote == -1).sum(),
            "return after +1": after.get(1),
            "return after -1": after.get(-1),
            "buy label after +1": (labels["label"][vote == 1] == "buy").mean(),
        }
    return pd.DataFrame(rows).T


def judge_group(data, votes, names):
    """Test one group on both halves of the training period."""
    chosen = votes[list(names)]
    results = []
    for part, start in [(data.loc[:MIDDLE], config.TRAIN_START), (data, "2017-01-01")]:
        account, trades = run_backtest(part, chosen, start)
        results.append(summary(account["value"], trades))
    first, second = results
    return {"first half": first["total return"], "second half": second["total return"],
            "worst half": min(first["total return"], second["total return"]),
            "drawdown": min(first["largest drawdown"], second["largest drawdown"]),
            "trades": first["trades"] + second["trades"]}


if __name__ == "__main__":
    train = load_data(config.TRAIN_END)
    votes = all_votes(train)
    labels = make_labels(train["total_close"])
    print(f"Any day: average return {labels['future_return'].mean():.2%}, buy label {(labels['label'] == 'buy').mean():.1%}")
    alone = judge_alone(votes, labels)
    alone.astype(float).round(4).to_csv("step5_backtest/factors_2013_2019.csv", index_label="factor")
    print(alone.round(3).to_string())

    groups = pd.DataFrame({" + ".join(g): judge_group(train, votes, g) for g in combinations(votes, 5)}).T
    groups = groups.sort_values("worst half", ascending=False)
    groups.round(4).to_csv("step5_backtest/groups_2013_2019.csv")
    print(groups.head(10).round(3).to_string())
    print("Best group:", groups.index[0])
