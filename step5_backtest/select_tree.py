"""Step 5a. Compare several tree sizes. Each year from 2016 to 2019 is classified by a tree trained on the years before."""
import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score

import config
from step1_data.market_data import load_data
from step2_labels.labels import make_labels
from step4_decision.tree import as_votes, classify
from step5_backtest.backtest import run_backtest, summary

if __name__ == "__main__":
    train = load_data(config.TRAIN_END)
    labels = make_labels(train["total_close"])["label"].loc[config.FIRST_TREE_DAY:]
    rows = []
    for depth in (2, 3, 4):
        for leaf in (30, 60, 100):
            answers = classify(train, config.FIRST_TREE_DAY, depth=depth, leaf=leaf)
            account, trades = run_backtest(train, as_votes(answers, train), config.FIRST_TREE_DAY)
            signal = answers["signal"].loc[labels.index]
            rows.append({"depth": depth, "leaf": leaf, "balanced accuracy": balanced_accuracy_score(labels, signal),
                         "accuracy": accuracy_score(labels, signal),
                         "total return": summary(account["value"], trades)["total return"], "trades": len(trades)})
    table = pd.DataFrame(rows).sort_values("balanced accuracy", ascending=False)
    table.round(4).to_csv("step5_backtest/trees_2016_2019.csv", index=False)
    print(table.round(3).to_string(index=False))
    print("We keep the best balanced accuracy. Answering at random gives 0.333.")
