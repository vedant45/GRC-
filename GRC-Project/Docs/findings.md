# Control findings (Module 3)

Four-part pattern: condition, criteria, cause, consequence. Evidence is simulated. See the Control Assessment tab for all 12 controls.

## CTRL-001 Individual accounts: Not Effective, Partially Implemented

| Part | Detail |
|---|---|
| Condition | Reception PCs use shared generic logins so staff can swap quickly (F04, EVD-004). Clinician accounts are assumed individual (A1) and are not yet tested |
| Criteria | The control requires every user to sign in with an individual account. POL-003 statement 1; NIST CSF 2.0 PR.AA-01; ISO/IEC 27001:2022 A.5.16; APP 11 |
| Cause | Shared logins were adopted for speed during shift changes. No rule forbids them and fast user switching has not been set up |
| Consequence | Misuse of patient records cannot be traced to a person, so a privacy breach could go unnoticed and an investigation could not name who accessed what (RISK-001) |
| Recommendation | Create individual accounts for all 15 reception and admin staff, enable fast user switching, remove generic accounts (CAP-002) |
| Severity | High |

## CTRL-003 MFA for all Microsoft 365 users: Not Effective, Partially Implemented (course worked example)

| Part | Detail |
|---|---|
| Condition | MFA is enabled on 2 of 50 accounts (4%) (EVD-001) |
| Criteria | The control requires MFA for all users, and the risk assessment assumes it. POL-003 statement 3; NIST CSF 2.0 PR.AA-03 |
| Cause | MFA was switched on only for the admin accounts when the tenant was set up |
| Consequence | A phished password gives an attacker access to mailboxes with patient data (RISK-004) |
| Recommendation | Enable MFA for all users with a dated rollout (CAP-003) |
| Severity | High |

## CTRL-008 Incident response plan: Not Effective, Not Implemented

| Part | Detail |
|---|---|
| Condition | No incident response plan exists. Nobody knows who to call or when a breach must be reported (F13, EVD-007) |
| Criteria | The control requires a written plan tested yearly. POL-005; NIST CSF 2.0 RS.MA-01, ID.IM-04; Privacy Act 1988 Part IIIC (assess a suspected eligible data breach within 30 days; notify the OAIC and affected individuals as soon as practicable if it is eligible); APP 11 |
| Cause | No policy gives anyone responsibility for incidents, and the notification duty was never assigned |
| Consequence | A breach could be handled late or not reported, leading to avoidable harm to patients, regulatory action and loss of trust (RISK-007, RISK-013) |
| Recommendation | Approve POL-005; name the Clinic Director as breach decision-maker; write the plan, templates and contact card; run a tabletop exercise (CAP-006) |
| Severity | Critical, because of the legal duty and the 30-day assessment clock. A single missing plan turns any incident into a compliance failure |

## CTRL-010 Key register and entry log: Not Effective, Not Implemented

| Part | Detail |
|---|---|
| Condition | BrightClean has after-hours key access and entries are not logged (F11, EVD-008) |
| Criteria | The control requires a key register and entry log for after-hours contractors. POL-003 statement 9; NIST CSF 2.0 PR.AA-06; ISO/IEC 27001:2022 A.7.2; SOC 2 CC6.4 |
| Cause | Keys were issued informally; no register, area limits or contract terms |
| Consequence | Unaccountable after-hours entry could expose patient paperwork, servers or equipment, with no way to detect or investigate it (RISK-006). Likelihood is limited because the contractor's data access is low |
| Recommendation | Start a key register and log; lock server and records areas; add key control and screening clauses to the contract (CAP-008) |
| Severity | Medium |
