"""Save the tables of a step in one Excel workbook, one value per column."""
import pandas as pd


def save_excel(path, sheets):
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        for name, table in sheets.items():
            table = table.reset_index()
            for column in table.select_dtypes("datetime"):
                table[column] = table[column].dt.date
            table.round(4).to_excel(writer, sheet_name=name, index=False)
            sheet = writer.sheets[name]
            sheet.freeze_panes = "B2"
            for cells in sheet.columns:
                sheet.column_dimensions[cells[0].column_letter].width = max(14, len(str(cells[0].value)) + 2)
    print("Saved", path)
