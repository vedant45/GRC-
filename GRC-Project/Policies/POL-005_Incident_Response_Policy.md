# POL-005 Incident Response Policy

> Northbeach Family Clinic is a fictional company. Law chosen for the scenario: Australia, Privacy Act 1988 (Cth) and the Notifiable Data Breaches (NDB) scheme (Part IIIC). Check current text on oaic.gov.au before using this policy in real life.

## Document control

| Field | Value |
|---|---|
| Policy ID and title | POL-005 Incident Response Policy |
| Version | 0.9 (Draft, awaiting approval) |
| Owner | Clinic Director |
| Approver | Clinic Director (for a larger board, the board) |
| Effective date | On approval |
| Review date | 12 months after effective date, and after every incident |
| Classification | Internal |

## 1. Purpose

This policy makes sure that when something goes wrong with clinic information or systems, people know who to tell, who decides, and what the law requires, so harm to patients is limited and duties to the regulator are met on time.

## 2. Scope

This policy applies to all staff, locums, contractors and vendors at all sites. It covers any suspected or actual security incident. An **incident** is any event that threatens the confidentiality, integrity or availability of clinic information or systems, for example lost laptops, wrong-patient emails, phishing that was clicked, ransomware, unauthorised access, or a vendor telling the clinic of a breach. A **data breach** is unauthorised access to, disclosure of, or loss of personal information. "Must" means mandatory. "Should" means expected unless an exception is approved. "May" means optional.

## 3. Policy statements

1. Any person who suspects an incident must report it to the Practice Manager or IT Officer immediately, and no later than the end of the same working day. Staff must not be blamed for reporting in good faith.
2. The Practice Manager must record every report in the incident log with the date and time it was discovered, what happened, which information and systems are involved, and who reported it.
3. The Clinic Director is the only role that may declare an incident, and must decide within 4 business hours of a report whether to declare one. If the Clinic Director is unavailable, the Practice Manager must act as deputy.
4. When an incident is declared, the Practice Manager must lead the response and must call the IT Officer, the IT provider and the Clinic Director. Contact numbers must be on the one-page contact card kept at each site.
5. The response team must contain the incident first (for example disconnect the device, disable the account) and must preserve evidence: no one may wipe, reimage or delete affected devices or logs until the Practice Manager confirms evidence has been copied.
6. If personal information is, or may be, involved, the Clinic Director must start an assessment of whether it is an eligible data breach under the NDB scheme immediately, and must complete it as quickly as possible and within 30 days of first suspecting the breach.
7. The Clinic Director must take reasonable steps during the assessment to limit harm, for example by recovering data, disabling access or warning those affected.
8. If the assessment finds an eligible data breach (access, disclosure or loss of personal information that is likely to result in serious harm to one or more individuals, and that remedial action has not prevented), the Clinic Director must notify the Office of the Australian Information Commissioner (OAIC) and the affected individuals as soon as practicable, using the templates in the incident response plan.
9. The Clinic Director must decide whether to notify others, such as the police, insurer, professional bodies and affected vendors, and must record each decision and reason.
10. The Practice Manager must complete a post-incident review within 10 working days of closing every declared incident and give it to the Clinic Director with actions for the CAP Tracker.
11. The clinic must test this policy at least once a year with a tabletop exercise and must record the result.
12. Vendors must notify the clinic of any breach affecting clinic data within 72 hours of becoming aware, as set in the contract (see POL-006).

## 4. Roles and responsibilities

- **Clinic Director:** declares incidents, leads the NDB assessment, decides on notification, owns this policy.
- **Practice Manager:** receives reports, keeps the log, leads the response, writes the post-incident review.
- **IT Officer and IT provider:** contain, preserve evidence, restore.
- **All staff:** report quickly, preserve evidence, follow instructions.

## 5. Exceptions

Exceptions must be requested in writing, approved by the Clinic Director, time-limited to no more than 6 months, recorded in the exceptions log, and supported by compensating controls. No exception may delay a legally required notification.

## 6. Compliance

The Practice Manager reports yearly to the Clinic Director on the number of incidents, time to declare, and the tabletop result. Breaches of this policy may lead to disciplinary action.

## 7. Related documents

POL-001 Information Security Policy; POL-004 Backup and Recovery Policy; POL-006 Third-Party Security Policy; Incident response plan and contact card (to be written under CAP-006); OAIC guidance "Data breach preparation and response".

## 8. Traceability

Addresses RISK-007 and RISK-013. Supports CTRL-008. Fixed by CAP-006. Closes GAP-005, GAP-015 and GAP-024. NIST CSF 2.0: RS.MA-01, RS.CO-02, ID.IM-04. ISO/IEC 27001:2022 Annex A: A.5.24. Privacy Act 1988: APP 11, Part IIIC (NDB scheme).

## 9. Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 0.9 | 2026-12-15 | Draft | (pending) Clinic Director |

## Quality checklist (run 2026-12-15)

- [x] Every statement uses must, should or may as defined
- [x] Every "must" is testable: incident log entries and times (2, 3), contact card on site (4), NDB assessment file with dates (6-8), review document (10), exercise record (11)
- [x] Can the clinic do it today? Statements 4, 6, 8 and 11 need the plan, contact card and templates from CAP-006 (due 2027-01-13)
- [x] Names roles, not people or products
- [x] Owner, approver, version and review date filled in
- [x] Traced to RISK, CTRL, GAP, CAP and CSF IDs
- [x] Readable in ten minutes
- Fixed during review: first draft said "report to the regulator when required"; replaced with the named decision-maker, the 30-day assessment and the "as soon as practicable" duty. Also removed a statement naming a specific email tool.
