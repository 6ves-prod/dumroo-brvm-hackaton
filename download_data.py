"""Download daily BRVM prices from Sikafinance, one month at a time."""
import io
import re
import time
from pathlib import Path

import pandas as pd
import requests

URL = "https://www.sikafinance.com/marches/download/{}"
SYMBOLS = {"SNTS.sn": "sonatel", "BRVMC": "brvm_composite"}
START, END = "2013-01-01", "2026-12-24"
RAW_DIR = Path("data/raw")


def download_month(session, symbol, token, first_day, last_day):
    form = {
        "dtFrom": first_day.strftime("%Y-%m-%d"),
        "dtTo": last_day.strftime("%Y-%m-%d"),
        "__RequestVerificationToken": token,
    }
    answer = session.post(URL.format(symbol), data=form, timeout=60)
    answer.raise_for_status()
    text = answer.content.decode("utf-8-sig")
    if not text.lstrip().startswith("symbole"):
        print("  no data for", first_day.strftime("%Y-%m"))
        return None
    return pd.read_csv(io.StringIO(text), sep=";", decimal=",")


def download_symbol(symbol):
    session = requests.Session()
    session.headers["User-Agent"] = "Mozilla/5.0"
    page = session.get(URL.format(symbol), timeout=60).text
    token = re.search(r'__RequestVerificationToken"[^>]*value="([^"]+)"', page).group(1)

    months = []
    for first_day in pd.date_range(START, END, freq="MS"):
        last_day = min(first_day + pd.offsets.MonthEnd(0), pd.Timestamp(END))
        months.append(download_month(session, symbol, token, first_day, last_day))
        time.sleep(1)
    return pd.concat(months, ignore_index=True)


if __name__ == "__main__":
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for symbol, name in SYMBOLS.items():
        table = download_symbol(symbol)
        table.columns = ["symbol", "date", "open", "high", "low", "close", "volume"]
        table.to_csv(RAW_DIR / f"{name}.csv", index=False)
        print(name, len(table), "rows, from", table["date"].iloc[0], "to", table["date"].iloc[-1])