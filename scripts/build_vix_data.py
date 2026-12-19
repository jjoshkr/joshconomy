#!/usr/bin/env python3
"""CBOE 공식 지수 이력에서 VIX / VIX3M 일별 종가를 받아 data/vix_daily.csv 로 합친다.

사용법: python3 scripts/build_vix_data.py
출처:   https://cdn.cboe.com/api/global/us_indices/daily_prices/{VIX,VIX3M}_History.csv
"""
import csv
import io
import pathlib
import urllib.request
from datetime import datetime

BASE = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{}_History.csv"
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "vix_daily.csv"


def closes(symbol):
    req = urllib.request.Request(BASE.format(symbol), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        text = r.read().decode("utf-8")
    out = {}
    for row in csv.DictReader(io.StringIO(text)):
        day = datetime.strptime(row["DATE"], "%m/%d/%Y").date().isoformat()
        close = float(row["CLOSE"])
        if close > 0:
            out[day] = close
    return out


def main():
    vix, vix3m = closes("VIX"), closes("VIX3M")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "vix", "vix3m"])
        for day in sorted(vix):
            m3 = vix3m.get(day)
            w.writerow([day, f"{vix[day]:.2f}", "" if m3 is None else f"{m3:.2f}"])
    print(f"{OUT}: {len(vix)} rows, {min(vix)} ~ {max(vix)}, VIX3M {len(vix3m)} rows from {min(vix3m)}")


if __name__ == "__main__":
    main()
