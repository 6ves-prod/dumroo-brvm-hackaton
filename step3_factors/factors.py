"""Step 3a. Compute the nine factors for each training day and save them in Excel."""
import pandas as pd

import config
from excel_file import save_excel
from step1_data.market_data import load_data
from step3_factors.kept import dividend_season, index_trend, strength, volatility, volume
from step3_factors.rejected import last_changes, momentum, rsi, trend

CANDIDATES = {
    "last_changes": last_changes,
    "trend": trend,
    "momentum": momentum,
    "rsi": rsi,
    "volume": volume,
    "volatility": volatility,
    "strength": strength,
    "index_trend": index_trend,
    "dividend_season": dividend_season,
}


def all_measures(data):
    return pd.DataFrame({name: factor.measure(data) for name, factor in CANDIDATES.items()})


def all_votes(data):
    measures = all_measures(data)
    return pd.DataFrame({name: factor.vote(measures[name]) for name, factor in CANDIDATES.items()})


if __name__ == "__main__":
    train = load_data(config.TRAIN_END)
    save_excel("step3_factors/factors.xlsx", {"measures": all_measures(train), "votes": all_votes(train)})
