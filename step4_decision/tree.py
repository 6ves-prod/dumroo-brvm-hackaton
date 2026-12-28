"""Step 4. Learn a decision tree: from the five measures of a day to buy, wait or sell."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree

import config
from step1_data.market_data import load_data
from step2_labels.labels import make_labels
from step3_factors.factors import all_measures

VOTES = {"buy": 1, "wait": 0, "sell": -1}


def train_tree(data, last_day, names, depth, leaf):
    """Learn from the labels known on last_day. Later prices never reach the tree."""
    past = data.loc[:last_day]
    labels = make_labels(past["total_close"])["label"]
    measures = all_measures(past)[names].dropna()
    days = measures.index.intersection(labels.index)
    # "balanced": the rare buy and sell days count as much as the many wait days.
    model = DecisionTreeClassifier(max_depth=depth, min_samples_leaf=leaf, class_weight="balanced", random_state=0)
    return model.fit(measures.loc[days], labels[days])


def explain(model, measures):
    """The questions that led to the answer, for example 'strength -0.080 <= -0.050'."""
    tree, node, path = model.tree_, 0, []
    while tree.children_left[node] != -1:
        name = model.feature_names_in_[tree.feature[node]]
        value, limit = measures[name], tree.threshold[node]
        path.append(f"{name} {value:.3f} {'<=' if value <= limit else '>'} {limit:.3f}")
        node = tree.children_left[node] if value <= limit else tree.children_right[node]
    return ", ".join(path)


def classify(data, start, names=None, depth=config.TREE_DEPTH, leaf=config.TREE_LEAF):
    """Classify each day with a tree trained on earlier years only, and never after 2019."""
    measures = all_measures(data)[names or config.FACTORS].dropna().loc[start:]
    last_days = pd.Series([min(f"{year - 1}-12-31", config.TRAIN_END) for year in measures.index.year], measures.index)
    parts = []
    for last_day, days in measures.groupby(last_days):
        model = train_tree(data, last_day, list(measures), depth, leaf)
        reasons = [explain(model, row) for _, row in days.iterrows()]
        parts.append(pd.DataFrame({"signal": model.predict(days), "reason": reasons}, index=days.index))
    return pd.concat(parts)


def as_votes(answers, data):
    """Give the answers to the engine as the vote of a single adviser, the tree."""
    return answers["signal"].map(VOTES).reindex(data.index, fill_value=0).to_frame("tree")


if __name__ == "__main__":
    model = train_tree(load_data(config.TRAIN_END), config.TRAIN_END, config.FACTORS, config.TREE_DEPTH, config.TREE_LEAF)
    figure, axes = plt.subplots(figsize=(22, 10))
    plot_tree(model, feature_names=config.FACTORS, class_names=list(model.classes_), filled=True, rounded=True,
              impurity=False, proportion=True, precision=3, fontsize=9, ax=axes)
    figure.tight_layout()
    figure.savefig("step4_decision/tree.png", dpi=110)
    weights = pd.Series(model.feature_importances_, config.FACTORS).sort_values(ascending=False)
    weights.round(3).to_csv("step4_decision/tree_weights.csv", index_label="factor", header=["weight"])
    print("Weight of each factor in the tree:", weights.round(2).to_dict())
