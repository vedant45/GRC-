"""Exports every workbook tab to data/*.csv (values, after recalculation) so GitHub shows readable diffs."""
import csv, os, sys, datetime
from openpyxl import load_workbook
wbp = sys.argv[1] if len(sys.argv) > 1 else "../Northbeach GRC Workbook.xlsx"
out = sys.argv[2] if len(sys.argv) > 2 else "../data"
os.makedirs(out, exist_ok=True)
wb = load_workbook(wbp, data_only=True)
for i, ws in enumerate(wb.worksheets, 1):
    if ws.title in ("README",): continue
    name = f"{ws.title.lower().replace(' ', '_')}.csv"
    with open(os.path.join(out, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for row in ws.iter_rows(values_only=True):
            row = ["" if v is None else (v.date().isoformat() if isinstance(v, datetime.datetime) else (round(v, 4) if isinstance(v, float) else v)) for v in row]
            while row and row[-1] == "": row.pop()
            if any(x != "" for x in row): w.writerow(row)
print("csv exported")
