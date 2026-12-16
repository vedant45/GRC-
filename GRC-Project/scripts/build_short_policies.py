"""Generates the shorter policy, standard and procedure drafts (POL-001, 002, 007, 008, STD-001, PRO-001)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import data as d
P = {p[0]: p for p in d.POLICIES}
EXC = "Exceptions must be requested in writing, approved by the Clinic Director, time-limited to no more than 6 months, recorded in the exceptions log, and supported by compensating controls."
DEF = '"Must" means mandatory. "Should" means expected unless an exception is approved. "May" means optional.'
def doc(pid, purpose, scope, stmts, roles, related, trace, compliance="Breaches may lead to disciplinary action. Compliance is checked as described in the Policy Register and the control assessment."):
    p = P[pid]
    s = "\n".join(f"{i}. {t}" for i, t in enumerate(stmts, 1))
    r = "\n".join(f"- **{a}:** {b}" for a, b in roles)
    kind = "Policy" if pid.startswith("POL") else ("Standard" if pid.startswith("STD") else "Procedure")
    open(f"../{p[9]}", "w").write(f"""# {pid} {p[1]}

> Northbeach Family Clinic is a fictional company. This is a draft written for the GRC portfolio project.

## Document control

| Field | Value |
|---|---|
| ID and title | {pid} {p[1]} |
| Type | {kind} |
| Version | {p[5]} (awaiting approval) |
| Owner | {p[3]} |
| Approver | {p[4]} |
| Effective date | On approval |
| Review date | 12 months after effective date |
| Classification | Internal |

## 1. Purpose

{purpose}

## 2. Scope

{scope} {DEF}

## 3. {'Steps' if kind=='Procedure' else 'Statements'}

{s}

## 4. Roles and responsibilities

{r}

## 5. Exceptions

{EXC}

## 6. Compliance

{compliance}

## 7. Related documents

{related}

## 8. Traceability

{trace}

## 9. Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| {p[5].split()[0]} | 2026-12-15 | Draft | (pending) {p[4]} |
""")
doc("POL-001","This is the master policy. It sets the clinic's approach to protecting patient and business information, names who is responsible, and links the other policies.","This policy applies to all staff, locums, contractors and vendors, all sites, and all information and systems the clinic uses.",
 ["The Clinic Director is accountable for information security and must approve this policy and every policy it links to.",
  "The Clinic Director must name a Practice Manager (policy and risk owner), an IT Officer (technical owner) and a breach decision-maker, and must record the roles in this policy.",
  "The clinic must protect patient information in line with the Privacy Act 1988 (Cth) and Australian Privacy Principle 11 (take reasonable steps to protect personal information).",
  "The Practice Manager must keep a risk register, and the Clinic Director must review it at least every quarter.",
  "Every High or Critical risk must have an owner, a treatment and a target date. Only the Clinic Director may accept a High or Critical risk, in writing, with a review date.",
  "Operating systems and applications on clinic laptops, PCs and servers must be patched at least monthly, and the IT Officer must give the Practice Manager a patch report each month. Unsupported software must be removed or replaced.",
  "All policies must be reviewed at least every 12 months and after any major incident or change, and the Practice Manager must keep the Policy Register current.",
  "The Practice Manager must give every new starter, including casual and locum staff, access to the policies on their first day and must keep a signed or logged acknowledgement.",
  "The IT Officer must keep an inventory of hardware, software and cloud services and the Practice Manager must rank them by criticality at least once a year.",
  "Each policy must be traceable to a risk, a legal duty or a framework requirement, and the Practice Manager must record that link in the Policy Register."],
 [("Clinic Director","owns this policy, approves all policies and risk acceptances."),("Practice Manager","maintains the register, the Policy Register and acknowledgements."),("IT Officer","owns technical controls, patching and inventories."),("All staff","follow policies and report problems.")],
 "POL-002 to POL-008, STD-001, PRO-001; Policy Register; Risk Register.",
 "Addresses RISK-007, RISK-014, RISK-015, RISK-017. Supports CTRL-009 and CTRL-012. Fixed by CAP-010 and CAP-014. Closes GAP-001, GAP-006, GAP-010, GAP-011, GAP-014, GAP-020. NIST CSF 2.0: GV.PO-01, GV.RR-02, ID.AM-01, ID.AM-02, PR.PS-02. ISO/IEC 27001:2022 Annex A: A.5.1, A.8.8. Privacy Act 1988 APP 11.")
doc("POL-002","This policy tells staff how they may use clinic systems, devices and information, so everyday habits do not put patients at risk. It replaces the 2019 one-page acceptable use policy.","This policy applies to everyone who uses clinic systems or information, including casual and locum staff, at all sites and when working away from the clinic.",
 ["Users must use clinic systems for clinic work and must keep personal use minimal and lawful.",
  "Users must only open patient records they need for their job and must not look up their own, family, friends' or colleagues' records without a work reason.",
  "Users must not share their password or sign in as someone else, and must lock their screen when leaving a workstation.",
  "Users must not send patient information by personal email, personal messaging or personal cloud storage.",
  "Users must not install software or connect personal storage devices to clinic computers without IT Officer approval.",
  "Users must report suspected phishing, lost devices and any mistake involving patient information to the Practice Manager or IT Officer on the same working day.",
  "Users must not take patient records off site on paper or removable media unless approved by the Practice Manager.",
  "The clinic may monitor and log use of its systems, and users must be told this when they join.",
  "Every user must read this policy on joining and every 12 months and acknowledge it."],
 [("Practice Manager","owns the policy and the acknowledgement record."),("Managers","make sure their teams follow it."),("All users","follow it and report problems.")],
 "POL-001, POL-003, POL-005, POL-007, POL-008.",
 "Addresses RISK-001 and RISK-009. Supports CTRL-007. Fixed by CAP-007. NIST CSF 2.0: PR.AT-01. ISO/IEC 27001:2022 Annex A: A.5.10, A.6.3. Privacy Act 1988 APP 11.")
doc("POL-007","This policy makes sure patient and business data is protected where it is stored and when it moves, so a lost device or stolen copy does not expose it.","This policy applies to all laptops, PCs, servers, removable media and cloud systems holding clinic information, at all sites and when off site.",
 ["Every laptop must have full-disk encryption switched on before it leaves the clinic or holds patient information.",
  "The IT Officer must keep a device inventory showing each laptop's owner and encryption status and must report encryption status to the Practice Manager every month.",
  "Recovery keys for encrypted devices must be stored by the IT Officer in a place separate from the device.",
  "Patient information must not be stored on removable media unless the media is encrypted and the Practice Manager has approved it.",
  "Patient information must be encrypted when sent over any network outside the clinic.",
  "Staff must report a lost or stolen device to the IT Officer immediately, and no later than 2 hours after they notice.",
  "The IT Officer must be able to disable or wipe a lost device within one business day of a report.",
  "Devices must be wiped securely before they are reused, sold or disposed of."],
 [("IT Officer","owns encryption, inventory and device recovery."),("Practice Manager","approves exceptions to storage rules."),("All users","protect devices and report loss.")],
 "POL-001, POL-002, POL-004, POL-005.",
 "Addresses RISK-008. Supports CTRL-006. Fixed by CAP-005. Closes GAP-004. NIST CSF 2.0: PR.DS-01. ISO/IEC 27001:2022 Annex A: A.8.24, A.8.1. Privacy Act 1988 APP 11.")
doc("POL-008","This policy makes sure every person who touches patient information knows the basics of protecting it, starting with phishing.","This policy applies to all staff, including casual and locum staff and contractors with system access.",
 ["Every new starter must complete security awareness training within 10 working days of starting, and before getting access to patient records if they are a casual or locum.",
  "Every staff member must complete awareness training at least every 12 months, and the Practice Manager must keep attendance records.",
  "Training must cover at least phishing, passwords and MFA, handling patient information, device security and how to report an incident.",
  "The clinic must run simulated phishing tests at least twice a year and the Practice Manager must report click and report rates to the Clinic Director.",
  "Staff who click a simulated or real phishing link must be offered extra coaching and must not be disciplined for reporting it.",
  "The clinic must provide a simple way to report phishing and must tell staff about current phishing messages within one business day of learning of them.",
  "The Practice Manager must give the Clinic Director a yearly summary of training completion and phishing results."],
 [("Practice Manager","owns the programme and records."),("Clinic Director","receives results and approves resources."),("All staff","complete training and report phishing.")],
 "POL-001, POL-002, POL-005.",
 "Addresses RISK-009. Supports CTRL-007. Fixed by CAP-007. Closes GAP-019. NIST CSF 2.0: PR.AT-01. ISO/IEC 27001:2022 Annex A: A.6.3. SOC 2: CC1.4, CC2.2. CIS v8: 14.")
doc("STD-001","This standard sets the specific password rules that POL-003 statement 4 refers to.","This standard applies to every account on clinic systems and every vendor account that can reach clinic data.",
 ["Passwords must be at least 14 characters.",
  "Passwords must not appear on a list of commonly used passwords.",
  "A password must not be reused on another system.",
  "A password manager approved by the IT Officer should be used.",
  "Passwords must be changed when compromise is suspected, and must not be changed on a routine calendar schedule without a reason.",
  "Default passwords must be changed before a system or device is used.",
  "MFA must be used where POL-003 statement 3 requires it, and a password alone must not be accepted for those systems."],
 [("IT Officer","owns this standard and configures systems to enforce it."),("All users","follow it.")],
 "POL-003 Access Control Policy; POL-002 Acceptable Use Policy.",
 "Addresses RISK-001 and RISK-004. Supports CTRL-003. NIST CSF 2.0: PR.AA-01, PR.AA-03. ISO/IEC 27001:2022 Annex A: A.5.17.")
doc("PRO-001","This procedure shows step by step how a leaver's access is removed, so POL-003 statement 5 (24 hours) is met every time.","This procedure applies to every staff member, locum or contractor with a clinic account, key or device who leaves or changes role.",
 ["The manager completes the leaver form at least 2 working days before the last day.",
  "The Practice Manager (HR duties) confirms the last day and sends the form to IT.",
  "IT disables the person's accounts at the end of the last working day.",
  "IT collects laptop, keys and cards, and records them.",
  "IT ticks the checklist and saves it as evidence.",
  "The Practice Manager checks the checklist within 5 working days.",
  "Each month the Practice Manager compares the HR leaver list with the account list and records the result. Any mismatch is fixed within 1 working day."],
 [("Managers","submit the leaver form."),("Practice Manager","confirms dates and does the monthly reconciliation."),("IT Officer","removes access and collects equipment.")],
 "POL-003 Access Control Policy; STD-001.",
 "Addresses RISK-003. Supports CTRL-002. Fixed by CAP-001. Closes GAP-017. NIST CSF 2.0: PR.AA-05. ISO/IEC 27001:2022 Annex A: A.5.18. SOC 2: CC6.2, CC6.3.")
print("short policies written")
