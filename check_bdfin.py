"""Check doubtful Sonatel days against BFIN, the official BRVM database."""
import time

import pandas as pd
import requests
from lxml import html

URL = "https://bfin.brvm.org/Activites_marche.aspx"
DATE_LIST = "ctl00$Main$DropDownList1"
START, END = "20130101", "20261224"


def to_number(text):
    return float(text.replace("\xa0", "").replace(" ", "").replace(",", "."))


def read_page(answer):
    answer.raise_for_status()
    return html.fromstring(answer.content.decode("utf-8"))


def ask_day(session, page, day):
    form = {field.get("name"): field.get("value") or ""
            for field in page.xpath("//input[@type='hidden']")}
    form["__EVENTTARGET"] = DATE_LIST
    form[DATE_LIST] = day
    page = read_page(session.post(URL, data=form, timeout=60))
    if page.xpath("//select/option[@selected]/@value") != [day]:
        raise ValueError(f"BFIN returned the wrong day for {day}")
    return page


def find_sonatel(page):
    for row in page.xpath("//tr[not(.//table)]"):
        cells = [cell.text_content().strip() for cell in row.xpath("./td")]
        if "SNTS" in cells:
            return to_number(cells[5]), to_number(cells[6])
    return None, None


def find_doubtful_days(sika, bfin_days):
    prices = sika[["open", "high", "low", "close", "volume"]]
    repeated = (prices == prices.shift()).all(axis=1)
    missing = bfin_days - set(sika["day"])
    return sorted((set(sika.loc[repeated, "day"]) & bfin_days) | missing)


if __name__ == "__main__":
    sika = pd.read_csv("data/raw/sonatel.csv")
    sika["day"] = pd.to_datetime(sika["date"], format="%d/%m/%Y").dt.strftime("%Y%m%d")

    session = requests.Session()
    session.headers["User-Agent"] = "Mozilla/5.0"
    page = read_page(session.get(URL, timeout=60))
    bfin_days = {d for d in page.xpath("//select/option/@value") if START <= d <= END}

    days = find_doubtful_days(sika, bfin_days)
    print(len(days), "doubtful days to check")
    rows = []
    for number, day in enumerate(days, start=1):
        page = ask_day(session, page, day)
        close, volume = find_sonatel(page)
        rows.append({"day": day, "close": close, "volume": volume})
        if number % 20 == 0:
            print(number, "/", len(days))
        time.sleep(0.3)

    result = pd.DataFrame(rows)
    result.to_csv("data/raw/bfin_check.csv", index=False)
    print(result["close"].isna().sum(), "days without Sonatel trade,",
        result["close"].notna().sum(), "real sessions")
