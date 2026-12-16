# Executive Summary: Information Security Position

**Northbeach Family Clinic (fictional) | Prepared 2026-12-16 | Data as at 2026-12-14 | For: Clinic Director**

**Purpose and scope.** This page summarises the security risks, control tests, framework gaps, vendors and compliance position for both sites, and what we need decided. IDs point to the workbook.

**Where we stand.** Today **11 of 17 risks are High** (none Critical). After the planned fixes are done and checked, **none** would remain High (average score 11.9 falls to 6.9). **0 of 12 controls are rated Effective**. Average maturity against NIST CSF 2.0 is **0.6 out of 4**, against a target of 2.8. This is the starting point, not a verdict on staff: most controls simply do not exist yet.

**Top five risks** (a five-way tie at 16; two impact-5 risks at 15, RISK-002 backups and RISK-005 NorthIT, sit just below)

| Risk | Score | Owner | Treatment (CAP, due) |
|---|---|---|---|
| RISK-003 Leavers keep access | 16 | Practice Manager | Leaver process (CAP-001, 2027-02-12) |
| RISK-004 Stolen password, MFA on 2 of 50 | 16 | IT Officer | MFA for everyone (CAP-003, 2027-02-12) |
| RISK-007 No policies or incident plan | 16 | Clinic Director | Policy set, plan (CAP-006, 2027-01-13; CAP-010) |
| RISK-008 30 unencrypted laptops | 16 | IT Officer | Encrypt all (CAP-005, 2027-02-12) |
| RISK-009 Phishing, no training | 16 | Practice Manager | Training and tests (CAP-007, 2027-02-12) |

**Biggest gaps (NIST CSF 2.0).** (1) Respond is at 0: no incident plan, and nobody is named to assess or report a breach to the OAIC (GAP-005, GAP-015, GAP-024). (2) Protect: laptops not encrypted, no training (GAP-004, GAP-019). (3) Govern and Recover: no supplier due diligence (GAP-007, GAP-009) and backups never restored (GAP-026).

**Vendors.** 2 of 6 are Tier 1: CarePoint EHR (85% Strong, illustrative answers) and NorthIT Services. **NorthIT worries me most**: 45% Weak, administrator access to everything, no MFA for its technicians (RISK-005, CAP-009).

**Compliance.** Of 54 mapped control-to-requirement pairs across NIST CSF, ISO 27001, SOC 2 and CIS v8, **0% are fully compliant** (strict method); counting partial as half gives 3% to 5%. This covers 12 mapped controls only, not whole frameworks. Mapping is to be verified against official sources (Docs/reference-check.md).

**Next 90 days: the five CAPs that matter most**

| CAP | Action | Owner | Due |
|---|---|---|---|
| CAP-006 | Approve incident plan; name breach decision-maker (Critical, legal duty) | Clinic Director | 2027-01-13 |
| CAP-003 | MFA for all 50 accounts | IT Officer | 2027-02-12 |
| CAP-004 | Offsite immutable backup and a tested restore | IT Officer | 2027-02-12 |
| CAP-005 | Encrypt all 30 laptops | IT Officer | 2027-02-12 |
| CAP-001 | Leaver process and monthly check | Practice Manager | 2027-02-12 |

**Decisions needed.** (1) Approve policies POL-001 to POL-008 and name the Clinic Director as breach decision-maker. (2) Fund the offsite backup service (quote needed). (3) Authorise the NorthIT remediation plan, with the option to replace NorthIT if it is not met. (4) Confirm acceptance RA-001 (Low risk RISK-017).

*Assumptions and illustrative data are listed in the workbook (Company Profile). Residual scores assume the CAPs are completed and verified.*
