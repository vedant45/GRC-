# AUD-001 Audit Report: CTRL-002 Leaver account disablement

> Northbeach Family Clinic is fictional. Evidence is course training data (EVD-003).

## 1. Executive summary

CTRL-002 is rated **Not Effective**. In a full test of 8 leavers, 3 accounts were still active more than 30 days after the person left. The control design is sound (POL-003 statement 5 requires removal within 24 hours) but it does not operate because no one owns the process. The fix is CAP-001.

## 2. Scope, criteria and method

See `AUD-001_Audit_Plan.md`. Population 8, sample 8. Method: examine and re-perform. Criteria: POL-003 statement 5; NIST CSF 2.0 PR.AA-05; ISO/IEC 27001:2022 A.5.18; SOC 2 CC6.2 and CC6.3.

## 3. Summary of results

| Control | Tested | Exceptions | Rating |
|---|---|---|---|
| CTRL-002 Leaver accounts disabled within 24 hours | 8 of 8 | 3 active after 30 days | Not Effective |

## 4. Finding F-AUD-001-1

| Part | Detail |
|---|---|
| Condition | 3 of 8 sampled leavers (37.5%) had active accounts more than 30 days after their last working day (EVD-003). Disable dates for the other 5 were not recorded in the extract, so the 24-hour target could not be confirmed for them |
| Criteria | POL-003 statement 5: IT must remove or change access within 24 hours of the last day. PRO-001 steps 1 to 6 |
| Cause | There is no defined, owned leaver process. HR and IT work separately and managers email IT only when they remember. No policy gives anyone the duty (5 Whys in CAP-001) |
| Consequence | A former employee could view patient records, which is a privacy breach that may be notifiable (RISK-003). Because reception uses shared logins (RISK-001), misuse might not be traceable |
| Recommendation | Create the leaver form and procedure; require submission 2 working days before the last day; disable within 24 hours; reconcile the HR leaver list to accounts monthly; record disable dates |
| Severity | High |

## 5. Management response

| Item | Response |
|---|---|
| Position | Agree with the finding and the rating |
| Owner | Practice Manager (IT Officer implements) |
| Actions | CAP-001: disable the 3 accounts immediately (done as correction), publish PRO-001, weekly interim check of the HR leaver list, monthly reconciliation |
| Date | Process live by 2027-02-12 (60 days from 2026-12-14) |
| Verification | Test the next 10 leavers; all must be disabled within 24 hours. Verifier: Clinic Director (not the owner) |

## 6. Appendix: evidence index

EVD-003 Leaver sample (course training data, simulated). Files in `Evidence/`.
