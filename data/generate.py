import csv
from pathlib import Path

from openpyxl import Workbook

base = Path(__file__).parent
rows = list(csv.reader((base / "sample.csv").open()))
wb = Workbook()
for r in rows:
    wb.active.append(r)
wb.save(base / "sample.xlsx")
for name, col, val in [
    ("unbalanced", 3, "1"),
    ("duplicate", 0, "1100"),
    ("invalid", 3, "NaN"),
    ("missing", 1, ""),
    ("classification", 2, "Crypto"),
    ("sign", 3, "-1"),
    ("both", 4, "1"),
    ("unmapped", 5, ""),
    ("precision", 3, "1.001"),
]:
    clone = [r.copy() for r in rows]
    clone[1][col] = val
    with (base / "invalid" / (name + ".csv")).open("w") as out:
        csv.writer(out, lineterminator="\n").writerows(clone)
