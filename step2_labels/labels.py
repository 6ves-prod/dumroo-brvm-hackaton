"""Step 2. Label each training day: buy, sell or wait, from the next 10 sessions."""
import pandas as pd

import config
from excel_file import save_excel
from step1_data.market_data import load_data


def make_labels(total_close):
    future_return = total_close.shift(-config.HORIZON) / total_close - 1
    label = pd.Series("wait", index=total_close.index)
    label[future_return > config.LABEL_THRESHOLD] = "buy"
    label[future_return < -config.LABEL_THRESHOLD] = "sell"
    return pd.DataFrame({"future_return": future_return, "label": label}).dropna()


if __name__ == "__main__":
    train = load_data(config.TRAIN_END)
    labels = make_labels(train["total_close"])
    print(len(train), "training days,", len(labels), "labelled")
    print(labels["label"].value_counts())
    save_excel("step2_labels/labels.xlsx", {"labels": train[["close", "dividend", "total_close"]].join(labels, how="inner")})
