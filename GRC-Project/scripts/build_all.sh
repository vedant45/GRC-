#!/usr/bin/env bash
# Rebuild everything from scripts/data.py. Run from the scripts/ folder.
set -euo pipefail
python3 build_workbook.py "../Northbeach GRC Workbook.xlsx"
python3 /mnt/skills/public/xlsx/scripts/recalc.py "../Northbeach GRC Workbook.xlsx" 90 2>/dev/null || python3 - <<'PY'
print("NOTE: recalc helper not found; open the workbook in Excel or LibreOffice once so formulas calculate and cache values.")
PY
python3 build_evidence.py
python3 build_short_policies.py
python3 export_csv.py
python3 make_pdfs.py
