"""Read the Excel workbook and add the dividends."""
import pandas as pd

import config


def add_dividends(table):
    table = table.copy()
    table["dividend"] = 0.0
    for day, amount in config.DIVIDENDS.items():
        sessions = table.index[table.index >= day]
        if len(sessions) and pd.Timestamp(day) >= table.index[0]:
            table.loc[sessions[0], "dividend"] = amount
    # Value of one share when each dividend is reinvested. It only looks back.
    daily_return = (table["close"] + table["dividend"]) / table["close"].shift(1)
    table["total_close"] = table["close"].iloc[0] * daily_return.fillna(1).cumprod()
    return table


def load_data(last_day):
    """Return the sessions up to last_day. Later prices never enter the program."""
    table = pd.read_excel(config.DATA_FILE, sheet_name=config.SHEET, index_col="date")
    return add_dividends(table.drop(columns="symbol").loc[:last_day])
