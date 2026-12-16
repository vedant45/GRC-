# Northbeach Family Clinic: GRC portfolio project

A complete, linked GRC project built from the "GRC Project Course: From Zero to Portfolio". It is based on a **fictional** clinic (50 staff, 2 sites, ~12,000 patient records). **No real people, companies or data. All evidence is simulated or illustrative and labelled that way.**

**Start here, in five minutes:**

1. Read [`Executive Summary.md`](Executive%20Summary.md) (also a one-page PDF).
2. Read [`Decision Log.md`](Decision%20Log.md) for the judgement calls.
3. Follow one weakness from risk to fix in [`Docs/traceability-stories.md`](Docs/traceability-stories.md).
4. Open the workbook (or the CSVs in `data/`) to dig in.

## What is in the repo

| Path | What it is | Course module |
|---|---|---|
| `Northbeach GRC Workbook.xlsx` | 19 tabs with working formulas, dropdowns, heat map, dashboard and 8 integrity checks | 1 to 9 |
| `data/*.csv` | One CSV per tab (values), so GitHub shows readable diffs | 1 to 9 |
| `Policies/` | POL-001 to POL-008, STD-001, PRO-001 (POL-003 model plus the three required, POL-004, 005, 006) | 6 |
| `Evidence/` | EVD-001 to EVD-012 (simulated, no personal data) | 3, 7 |
| `Audit/` | AUD-001 plan, evidence request list and report (mock audit of CTRL-002) | 7 |
| `Docs/` | Findings, gap summary, vendor assessments, risk acceptance, reference check, stories, exercise answers | 2 to 8 |
| `Executive Summary.md/.pdf`, `Decision Log.md/.pdf` | Portfolio write-ups | 9 |
| `scripts/` | Python that rebuilds the workbook, CSVs, evidence and policy drafts from one data file | n/a |

## The numbers

17 risks (11 High inherent, none High after planned treatment) | 12 controls assessed (0 Effective) | 26 NIST CSF 2.0 requirements (avg maturity 0.6 vs target 2.8) | 6 vendors tiered, 3 assessed | 10 policy documents | 54 control-to-requirement pairs over 4 frameworks | 1 mock audit | 16 corrective actions | 8 of 8 integrity checks pass.

## How the IDs link (the spine)

`RISK-###` -> `CTRL-###` (Control IDs) -> `EVD-###` (evidence) -> `GAP-###` (NIST CSF 2.0) -> `POL-###` (policy) -> `CAP-###` (fix). Vendors use `VND-###`, audits `AUD-###`, risk acceptances `RA-###`. See the **ID Key** tab. Example: RISK-003 -> CTRL-002 (Not Effective, EVD-003) -> GAP-017 (PR.AA-05) -> POL-003 statement 5 / PRO-001 -> AUD-001 -> CAP-001.

## Assumptions and limits (please read)

- Fictional company; Australian law chosen (Privacy Act 1988, APP 11, NDB scheme). Assumptions A1 to A11 are in the workbook's Company Profile tab.
- **Residual risk = expected score after the planned CAPs are verified.** Current reality is in the Control Assessment tab (0 of 12 effective).
- **Compliance % covers 12 mapped controls only**, not whole frameworks.
- VND-001 and VND-003 questionnaire answers are **illustrative**. VND-002 is the course worked example.
- **Framework mapping is not certified.** Some references were cross-checked against public listings; the rest are flagged "verify" in `Docs/reference-check.md` and in the mapping tab. Check official sources before relying on any of it.
- Policies are drafts and unapproved. RA-001 approval is pending.
- This is a learning project, not legal or professional advice.

## Rebuild

```bash
pip install -r requirements.txt     # openpyxl, python-docx
cd scripts && ./build_all.sh        # needs LibreOffice (soffice) to recalculate and pandoc to make PDFs
```

Edit `scripts/data.py` (single source of truth for risks, controls, gaps, vendors, CAPs, mapping), then rebuild. The workbook uses the formulas given in the course, so it recalculates when you change inputs.

## Course inconsistencies I found and fixed

- Lesson 8.1 says the leaver issue appears as GAP-002, but GAP-002 is MFA in Module 4. I created GAP-017 for leavers.
- The worked example for GAP-001 links to "RISK for no policies" with no ID; I used RISK-007.

## Licence

Content is released under the MIT licence (see `LICENSE`). Course text and framework names belong to their owners.
