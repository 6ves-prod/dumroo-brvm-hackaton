"""Step 4. Turn the five votes of each training day into a signal and save them in Excel."""
import config
from excel_file import save_excel
from step1_data.market_data import load_data
from step3_factors.factors import all_votes


def make_decisions(data):
    votes = all_votes(data)[config.FACTORS]
    table = data[["close"]].join(votes)
    table["score"] = votes.mean(axis=1)
    table["signal"] = "wait"
    table.loc[table["score"] >= config.BUY_SCORE, "signal"] = "buy"
    table.loc[table["score"] <= config.SELL_SCORE, "signal"] = "sell"
    return table


if __name__ == "__main__":
    save_excel("step4_decision/decisions.xlsx", {"decisions": make_decisions(load_data(config.TRAIN_END))})
