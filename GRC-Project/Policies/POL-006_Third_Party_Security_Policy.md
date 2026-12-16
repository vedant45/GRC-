# POL-006 Third-Party Security Policy

> Northbeach Family Clinic is a fictional company.

## Document control

| Field | Value |
|---|---|
| Policy ID and title | POL-006 Third-Party Security Policy |
| Version | 0.9 (Draft, awaiting approval) |
| Owner | Practice Manager |
| Approver | Clinic Director |
| Effective date | On approval |
| Review date | 12 months after effective date |
| Classification | Internal |

## 1. Purpose

This policy makes sure that suppliers who handle clinic information, connect to clinic systems or enter clinic premises are known, checked in proportion to the harm they could cause, and held to written security duties. The clinic stays responsible to patients even when a supplier causes the problem.

## 2. Scope

This policy applies to every supplier, contractor and service provider of the clinic, at all sites, including cloud systems, managed IT, payroll, pathology portals, booking systems and cleaning. "Must" means mandatory. "Should" means expected unless an exception is approved. "May" means optional.

## 3. Policy statements

1. The Practice Manager must keep a Vendor Register listing every supplier, the service, the data and access involved, an internal owner and the contract end date, and must review the list at least every 6 months.
2. Every supplier must be given a tier before contract or renewal, scored 1 to 3 on data sensitivity, access, business criticality and replaceability (total 10 to 12 is Tier 1, 7 to 9 is Tier 2, 4 to 6 is Tier 3).
3. Due diligence must be completed before a contract is signed or renewed: Tier 1 needs the full ten-question assessment plus independent assurance (SOC 2 Type II or ISO/IEC 27001 covering the service) and contract review; Tier 2 needs the short questionnaire and a certificate or summary report; Tier 3 needs a basic checklist.
4. Each assessment must end in a decision (approve, approve with conditions, do not approve until remediated, reject or escalate) recorded with the reasons. A Tier 1 supplier scoring under 60% must not be approved until remediated.
5. Every contract with a Tier 1 or Tier 2 supplier must include: security requirements; a right to receive assurance reports; breach notification to the clinic within 72 hours; a right to request evidence or audit; disclosure of subcontractors with the same duties passed on; return and secure deletion of clinic data at exit; and minimum cyber insurance.
6. Any supplier with administrator access must use named individuals with MFA, and the clinic must review that access list at least every quarter.
7. Any supplier with physical access must be covered by the key register and entry log (see POL-003).
8. The Practice Manager must reassess Tier 1 suppliers at least every 12 months, Tier 2 at least every 24 months and Tier 3 at renewal, and after any incident or major change of service.
9. When reading a SOC 2 report the reviewer must read every exception and every complementary user entity control (CUEC), record whether the clinic meets each CUEC, and record any carve-out of subservice organisations.
10. When a supplier relationship ends, the Practice Manager must confirm within 10 working days that access is removed and that data has been returned or deleted, and must keep the confirmation.
11. Suppliers must tell the clinic within 72 hours of any breach affecting clinic information, and the clinic must handle it under POL-005.

## 4. Roles and responsibilities

- **Practice Manager:** owns this policy, the Vendor Register and the assessments.
- **Internal supplier owner:** day-to-day contact, makes sure the contract and reviews happen.
- **IT Officer:** checks technical access (accounts, MFA, logs) for suppliers.
- **Clinic Director:** approves Tier 1 decisions and any exception.

## 5. Exceptions

Exceptions must be requested in writing, approved by the Clinic Director, time-limited to no more than 6 months, recorded in the exceptions log, and supported by compensating controls (for example extra monitoring while a supplier remediates).

## 6. Compliance

The Practice Manager reports open supplier conditions and overdue reviews to the Clinic Director every quarter. Breaches may lead to disciplinary action. Supplier breaches may lead to remediation requirements, or termination.

## 7. Related documents

POL-003 Access Control Policy; POL-005 Incident Response Policy; Vendor Register and Vendor Assessment tabs of the workbook; Docs/vendor-assessments.md.

## 8. Traceability

Addresses RISK-005, RISK-006, RISK-010, RISK-011, RISK-012, RISK-016. Supports CTRL-011. Fixed by CAP-009, CAP-011, CAP-012, CAP-013. Closes GAP-007, GAP-008, GAP-009. NIST CSF 2.0: GV.SC-01, GV.SC-04, GV.SC-06. ISO/IEC 27001:2022 Annex A: A.5.19. SOC 2: CC9.2. CIS v8: 15.

## 9. Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 0.9 | 2026-12-15 | Draft | (pending) Clinic Director |

## Quality checklist (run 2026-12-15)

- [x] Every statement uses must, should or may as defined
- [x] Every "must" is testable: register exists (1), tier recorded (2), assessment files (3, 4), contract clauses (5), access list review (6), dates (8, 10)
- [x] Can the clinic do it today? Partly. The register and tiers exist; Tier 1 contract clauses depend on CAP-009 and CAP-012
- [x] Names roles, not people or products (suppliers named only in the register)
- [x] Owner, approver, version and review date filled in
- [x] Traced to RISK, CTRL, GAP, CAP and CSF IDs
- [x] Readable in ten minutes
- Fixed during review: "regularly" in the first draft became fixed review cycles by tier; "right to audit" now says "request evidence or audit" so a small clinic can realistically use it.
