# Vendor risk work (Module 5)

Scores and decisions come from the Vendor Register and Vendor Assessment tabs. **VND-002 is the course worked example. VND-001 and VND-003 answers are ILLUSTRATIVE: invented for practice and labelled so in the workbook.** Do not treat them as facts about any real product.

## Tiering and two scores I would challenge

| Vendor | Data | Access | Critical | Replace | Total | Tier |
|---|---|---|---|---|---|---|
| VND-001 CarePoint EHR | 3 | 1 | 3 | 3 | 10 | Tier 1 |
| VND-002 MedSched | 3 | 2 | 2 | 2 | 9 | Tier 2 |
| VND-003 NorthIT Services | 3 | 3 | 3 | 2 | 11 | Tier 1 |
| VND-004 ClearPay | 3 | 1 | 2 | 2 | 8 | Tier 2 |
| VND-005 PathLink | 3 | 1 | 2 | 2 | 8 | Tier 2 |
| VND-006 BrightClean | 2 | 2 | 1 | 1 | 6 | Tier 3 |

1. **VND-006 BrightClean, Access scored 2.** F11 says the contractor has after-hours key access with no log. The scale gives 2 for physical entry to *non-sensitive* areas. Nothing says the keys are limited that way, and the server and records areas are in the same buildings, so 3 is defensible. That moves the total to 7 and the tier to Tier 2. I kept the course score so the register matches the course, and I handle the issue through RISK-006 and CAP-008. Once keys are limited (CAP-008) the 2 is correct.
2. **VND-003 NorthIT, Replaceability scored 2.** NorthIT is the clinic's only managed IT capability and holds the administrator accounts, so replacing it means weeks to months of handover, which is a 3. The total becomes 12. It stays Tier 1, so the decision is unchanged, but the score would show how hard exit is.

## VND-001 CarePoint EHR (Tier 1) - ILLUSTRATIVE answers

Points 17 of 20 = **85% Strong**. Decision (Tier 1, Strong): **Approve.**
Conditions to attach anyway: read the one access review exception in the SOC 2 Type II report and decide if it affects the clinic; check the complementary user entity controls (CUECs) are met, especially the clinic's own user access reviews; add a 72-hour breach notice clause and a recovery time target to the contract (notice is currently in business days); write the clinic's EHR downtime procedure (CAP-013).

## VND-003 NorthIT Services (Tier 1) - ILLUSTRATIVE answers

Weaker on Access (Q2 No: no MFA for technician access) and Incident response (Q4 No: no tested plan or notification time). Points 9 of 20 = **45% Weak**. Decision (Tier 1, Weak): **Do not approve until remediated.**
NorthIT is the incumbent, so rejecting it overnight is not realistic. The practical decision is to continue under a dated remediation plan (CAP-009): restrict admin access to named staff with MFA and logging by 2027-01-31, sign the six clauses below, obtain a SOC 2 or ISO 27001 plan, and reassess in 6 months. If NorthIT does not remediate, start replacement. The Practice Manager reviews NorthIT admin sign-ins monthly meanwhile.

### Six clauses I would insist on in NorthIT's contract (it has administrator access to everything)

1. **Named administrators with MFA and least privilege.** Only named NorthIT staff may hold admin access, with MFA, removed within 24 hours when a technician leaves or changes role. The clinic may review the list on request.
2. **Breach notification within 24 hours** of NorthIT becoming aware of any suspected compromise of its own systems or of clinic data (tighter than the 72-hour minimum in POL-006 because of their access), so the clinic can start its 30-day NDB assessment.
3. **Logging and audit rights.** NorthIT must keep session logs of admin actions on clinic systems for at least 12 months, supply them on request, and give the clinic the right to request evidence or audit.
4. **Subcontractors.** NorthIT must disclose subcontractors (including any after-hours support provider) and pass on the same duties.
5. **Exit.** On termination NorthIT must hand over all credentials, documentation and data, remove its own access, securely delete clinic data, and support transition for a stated period.
6. **Assurance, insurance and service levels.** NorthIT must give annual independent assurance (SOC 2 Type II or ISO/IEC 27001 covering the service) or a dated plan to get it, hold cyber and professional indemnity insurance at stated minimums, and meet stated response and recovery times. Liability and indemnity terms to be set with legal counsel.

## VND-002 MedSched (Tier 2): course worked example

13 of 20 = **65% Acceptable**. Decision (Tier 2, Acceptable): **Approve.** Conditions requested anyway: 72-hour breach notification clause, MFA enforced for the clinic's admins, a date for a SOC 2 report (CAP-012).

## Not yet assessed

VND-004 ClearPay and VND-005 PathLink are Tier 2 and need a short questionnaire plus a certificate or summary report (CAP-011, due 2027-03-14). VND-006 BrightClean is Tier 3: basic checklist plus key control (CAP-008).

## Three-plus vendor risks in the Risk Register (Vendor ID in column V)

RISK-005 (VND-003), RISK-006 (VND-006), RISK-010 (VND-002), RISK-011 (VND-001), RISK-012 (VND-005), RISK-016 (VND-004).
