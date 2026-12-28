"""Put all the data in one Excel workbook, one value per column."""
import pandas as pd

OUTPUT = "data/brvm_data.xlsx"
COLUMNS = ["symbol", "date", "open", "high", "low", "close", "volume"]


def load_raw(name):
    table = pd.read_csv(f"data/raw/{name}.csv")
    table["date"] = pd.to_datetime(table["date"], format="%d/%m/%Y")
    return table[COLUMNS]


def load_clean():
    table = pd.read_csv("data/clean.csv", parse_dates=["date"])
    table["symbol"] = "SNTS.sn"
    return table[COLUMNS + ["index_close"]]


if __name__ == "__main__":
    sheets = {
        "sonatel_clean": load_clean(),
        "sonatel_raw": load_raw("sonatel"),
        "index_raw": load_raw("brvm_composite"),
    }
    with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:
        for name, table in sheets.items():
            table.to_excel(writer, sheet_name=name, index=False)
            sheet = writer.sheets[name]
            sheet.freeze_panes = "A2"
            for letter in "ABCDEFGH":
                sheet.column_dimensions[letter].width = 14
            for cell in sheet["B"][1:]:
                cell.number_format = "dd/mm/yyyy"
            print(name, len(table), "rows,", len(table.columns), "columns")