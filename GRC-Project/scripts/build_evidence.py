"""Creates the simulated evidence files in Evidence/ from data.py (all clearly labelled SIMULATED)."""
import csv, os, datetime as dt, sys
sys.path.insert(0, os.path.dirname(__file__))
import data as d
out = "../Evidence"; os.makedirs(out, exist_ok=True)
# EVD-001 MFA report: 2 of 50
with open(f"{out}/EVD-001_m365_mfa_report.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["# SIMULATED course training data: MFA registered on 2 of 50 accounts"]); w.writerow(["account","mfa_registered"])
    for i in range(1,51): w.writerow([f"acct-{i:03d}","Yes" if i<=2 else "No"])
# EVD-002 backup log: 28 of 30 succeeded
with open(f"{out}/EVD-002_backup_log.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["# SIMULATED course training data: 28 of last 30 nightly jobs succeeded; no restore ever tried (IT officer interview)"]); w.writerow(["night","result"])
    for k in range(30):
        day = dt.date(2026,11,10)+dt.timedelta(days=k); w.writerow([day.isoformat(), "Failed" if day in (dt.date(2026,11,19),dt.date(2026,12,2)) else "Success"])
# EVD-003 leaver sample: 3 of 8 active > 30 days
with open(f"{out}/EVD-003_leaver_sample.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["# SIMULATED course training data: 3 of the last 8 leavers still active more than 30 days after departure. Disable dates for the other 5 were not recorded in the extract."]); w.writerow(["leaver","last_working_day","account_status_on_2026-12-10"])
    rows = [("L01","2026-09-18","Active (more than 30 days)"),("L02","2026-10-02","Active (more than 30 days)"),("L03","2026-10-30","Active (more than 30 days)"),("L04","2026-06-12","Disabled (date not recorded)"),("L05","2026-07-03","Disabled (date not recorded)"),("L06","2026-08-14","Disabled (date not recorded)"),("L07","2026-11-06","Disabled (date not recorded)"),("L08","2026-11-27","Disabled (date not recorded)")]
    for r in rows: w.writerow(r)
memos = {
 "EVD-004_shared_logins_note.md":("Observation and interview: shared reception logins","Scenario fact F04. The Practice Manager confirms reception PCs use shared generic logins so staff can swap quickly. Real evidence would be a local and Microsoft 365 account export showing generic accounts and sign-in logs showing one account used by several people."),
 "EVD-005_laptop_encryption_note.md":("Laptop inventory with encryption status","Scenario fact F14 and assumption A2. 30 of 30 laptops are not encrypted. Real evidence would be a device management or BitLocker status export with serial numbers."),
 "EVD-006_training_records_nil.md":("Training records request: nil return","Scenario fact F15. No security awareness training has ever been given, so no attendance records exist. Real evidence would be an LMS export or signed attendance sheets."),
 "EVD-007_ir_plan_nil.md":("Incident response plan request: nil return","Scenario fact F13. No plan exists and nobody knows who to call or when a breach must be reported."),
 "EVD-008_key_register_nil.md":("Key register request: nil return","Scenario fact F11. BrightClean holds after-hours keys and entries are not logged. Real evidence would be the key register and door or alarm logs."),
 "EVD-009_patch_report_requested.md":("Patch compliance report: REQUESTED, not received","Scenario is silent on patching (assumption A4). Request sent to the IT Officer for a report of missing updates for all laptops, PCs and the file server. CTRL-009 stays Not Tested until it arrives."),
 "EVD-010_vendor_files_requested.md":("Vendor onboarding files: REQUESTED, not received","Request sent to the Practice Manager for contracts, questionnaires and any security review for VND-001 to VND-006. CTRL-011 stays Not Tested until they arrive."),
 "EVD-011_policy_review_note.md":("Policy set review","Scenario fact F12. Only a one-page acceptable use policy from 2019 exists and nothing shows it was reviewed since. Real evidence would be the policy file with version history."),
 "EVD-012_vendor_questionnaires_note.md":("Vendor questionnaire responses (illustrative)","VND-002 responses are the course worked example. VND-001 and VND-003 responses are INVENTED for practice and marked [ILLUSTRATIVE] in the workbook Vendor Assessment tab and in Docs/vendor-assessments.md. Real evidence would be the vendors' signed questionnaires, SOC 2 reports and certificates."),
}
for fn,(t,body) in memos.items():
    open(f"{out}/{fn}","w").write(f"# {fn[:7]}: {t}\n\n> **SIMULATED.** This is not real evidence. Northbeach Family Clinic is fictional.\n\n{body}\n\nCollected by: GRC analyst (learner). Date: {'2026-12-14' if fn.startswith('EVD-012') else '2026-12-10'}. Patient data: none.\n")
open(f"{out}/README.md","w").write("# Evidence folder\n\nAll files are SIMULATED from scenario facts or course training data. They exist so every control rating in the workbook points to something you can open. See the Evidence Index tab or `data/evidence_index.csv`. In real work, redact personal data before saving evidence here.\n")
print("evidence written")
