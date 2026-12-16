# RA-001 Risk acceptance (Module 8, exercise 5)

| Field | Value |
|---|---|
| Risk ID | RISK-017 Assets not ranked by criticality (linked gap GAP-012, NIST CSF ID.AM-05, gap of 1) |
| Rating | Inherent 4 Low (likelihood 2, impact 2). Residual 4 Low |
| Reason for accepting | Fixing it fully would cost more than it saves. The vendor tiers (Vendor Register) and this risk register already rank the key systems well enough for a 50-person clinic, and the maturity target for this subcategory is 2, not 3 |
| Compensating controls | Vendor tiering (CarePoint EHR and NorthIT are Tier 1); the EHR downtime procedure (CAP-013) names the order in which systems are restored; the IT inventory (CAP-014) records system owners |
| Approver | Clinic Director (a Low risk would not need written approval, but this is recorded for practice. Approval is PENDING: this is a fictional clinic and no real person has signed) |
| Date proposed | 2026-12-14 |
| Expiry or review date | 2027-12-14, or sooner after any major outage or system change |
| Conditions that end the acceptance | An incident where recovery order was wrong; adding a new critical system; moving the gap target above 2 |
