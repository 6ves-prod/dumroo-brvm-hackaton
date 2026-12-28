"""Build one clean table from the raw Sikafinance and BFIN files."""
import pandas as pd

SPLIT_DATE = "2026-10-26"
SPLIT_RATIO = 10
NOT_IN_BFIN = pd.to_datetime(["2017-06-22"])  # copy of the previous day
VOLUME_FIXES = {"2025-11-07": 39640}  # Sikafinance shows 0, BFIN shows 3,964 before the split
PRICES = ["open", "high", "low", "close"]


def load_sika(name):
    table = pd.read_csv(f"data/raw/{name}.csv")
    table["date"] = pd.to_datetime(table["date"], format="%d/%m/%Y")
    return table.set_index("date").drop(columns="symbol").sort_index()


def load_bfin():
    table = pd.read_csv("data/raw/bfin_check.csv", dtype={"day": str})
    table["date"] = pd.to_datetime(table["day"], format="%Y%m%d")
    table = table.set_index("date").drop(columns="day")
    before_split = table.index < SPLIT_DATE
    table.loc[before_split, "close"] /= SPLIT_RATIO
    table.loc[before_split, "volume"] *= SPLIT_RATIO
    return table


def apply_bfin(sika, bfin):
    no_trade = bfin.index[bfin["close"].isna()].union(NOT_IN_BFIN)
    real = bfin.dropna().copy()
    for column in PRICES:
        real[column] = real["close"]

    removed = sika.index.intersection(no_trade)
    corrected = sika.index.intersection(real.index)
    added = real.index.difference(sika.index)
    print("removed", len(removed), "| corrected", len(corrected), "| added", len(added))

    kept = sika.drop(removed.union(corrected))
    return pd.concat([kept, real[PRICES + ["volume"]]]).sort_index()


def check(table):
    assert table.index.is_unique, "duplicate dates"
    assert table.notna().all().all(), "empty cells"
    assert (table[PRICES] > 0).all().all(), "price not positive"
    assert (table["volume"] > 0).all(), "volume not positive"
    assert (table["high"] >= table[["open", "close"]].max(axis=1)).all(), "high too low"
    assert (table["low"] <= table[["open", "close"]].min(axis=1)).all(), "low too high"


if __name__ == "__main__":
    table = apply_bfin(load_sika("sonatel"), load_bfin())
    index_close = load_sika("brvm_composite")["close"]
    table["index_close"] = index_close.reindex(table.index, method="ffill")
    for day, volume in VOLUME_FIXES.items():
        table.loc[day, "volume"] = volume
    check(table)
    table.to_csv("data/clean.csv")
    table.to_csv("data/clean_excel.csv", sep=";", decimal=",", date_format="%d/%m/%Y")
    print(len(table), "clean days, from", table.index[0].date(), "to", table.index[-1].date())