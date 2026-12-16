# POL-004 Backup and Recovery Policy

> Northbeach Family Clinic is a fictional company.

## Document control

| Field | Value |
|---|---|
| Policy ID and title | POL-004 Backup and Recovery Policy |
| Version | 0.9 (Draft, awaiting approval) |
| Owner | IT Officer |
| Approver | Clinic Director |
| Effective date | On approval |
| Review date | 12 months after effective date |
| Classification | Internal |

## 1. Purpose

This policy makes sure the clinic can get its information back after a deletion, failure, fire or ransomware attack, and can prove it.

## 2. Scope

This policy applies to all clinic data held on clinic-run systems at both sites, including the on-site file server and scanned referral letters. Data held by vendors in cloud systems (for example the patient record system) is covered by POL-006 and the vendor contract. "Must" means mandatory. "Should" means expected unless an exception is approved. "May" means optional.

## 3. Policy statements

1. Backups of all in-scope data must run at least daily.
2. The IT Officer must confirm each weekday that the previous night's backup succeeded and must record any failure in the ticket system the same day.
3. Every backup set must include at least one copy stored outside the building, separate from the live system and protected from change or deletion by ransomware (immutable or offline).
4. Backups must be encrypted in storage and in transit.
5. Backups must be restored as a test at least every quarter: 5 sample files and one full folder, with file integrity checked before the restore is accepted as successful.
6. The IT Officer must record each restore test (date, what was restored, result, who checked) and give it to the Practice Manager within 5 working days.
7. The recovery time target for the file server is 1 business day, and the recovery point target is no more than 24 hours of lost work. The IT Officer must report to the Clinic Director if a test shows the target cannot be met.
8. Backup copies must be verified as intact before they are used to restore live data.
9. Backup administrator access must be limited to named individuals and protected by MFA.
10. The Clinic Director must be told within 1 business day if backups have failed on 3 or more consecutive nights.

## 4. Roles and responsibilities

- **IT Officer:** accountable for backups, daily checks and quarterly restore tests.
- **IT provider:** operates the offsite copy as agreed in the contract and gives job logs on request.
- **Practice Manager:** receives test results and checks that tests happen.
- **Clinic Director:** approves this policy and any exception, and receives escalations.

## 5. Exceptions

Exceptions must be requested in writing, approved by the Clinic Director, time-limited to no more than 6 months, recorded in the exceptions log, and supported by compensating controls.

## 6. Compliance

The Practice Manager checks restore test records each quarter. Missed tests are reported to the Clinic Director. Breaches may lead to disciplinary action.

## 7. Related documents

POL-001 Information Security Policy; POL-005 Incident Response Policy; POL-006 Third-Party Security Policy; POL-007 Data Protection and Encryption Policy.

## 8. Traceability

Addresses RISK-002 and RISK-011 (downtime and recovery). Supports CTRL-004 and CTRL-005. Fixed by CAP-004 and CAP-013. Closes GAP-003, GAP-025 and GAP-026. NIST CSF 2.0: PR.DS-11, RC.RP-01, RC.RP-03. ISO/IEC 27001:2022 Annex A: A.8.13. Privacy Act 1988 APP 11 (protect personal information from loss).

## 9. Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 0.9 | 2026-12-15 | Draft | (pending) Clinic Director |

## Quality checklist (run 2026-12-15)

- [x] Every statement uses must, should or may as defined
- [x] Every "must" is testable: job logs (2, 10), offsite copy exists (3), restore test records (5, 6), recovery time in test results (7)
- [x] Can the clinic do it today? Not yet. Statements 3, 4, 5 and 9 depend on CAP-004
- [x] Names roles, not people or products (no backup brand named)
- [x] Owner, approver, version and review date filled in
- [x] Traced to risk, control and framework IDs
- [x] Readable in ten minutes
- Fixed during review: an early draft said "backups should be tested regularly"; changed to a quarterly "must" with a defined test.
