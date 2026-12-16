# Risk-to-fix stories (be ready to tell these out loud)

## 1. Leavers keep access

RISK-003 (leaver accounts stay active, inherent 16 High) is addressed by CTRL-002. The assessment found 3 of 8 leavers still active after 30 days (EVD-003), so CTRL-002 is Not Effective. That is GAP-017 against NIST CSF PR.AA-05. It maps to ISO 27001 A.5.18 and SOC 2 CC6.2 and CC6.3. POL-003 statement 5 and PRO-001 require disablement within 24 hours. The mock audit AUD-001 confirmed the finding. The fix is CAP-001: the leaver form, a 24-hour disable, a monthly reconciliation, and a re-test on the next 10 leavers by someone other than the owner. When it closes, residual risk drops from 16 to 8.

## 2. One MFA gap, one phishing story

RISK-004 (MFA only on 2 of 50 accounts, with phishing arriving weekly, inherent 16 High) is addressed by CTRL-003 and CTRL-007. MFA is registered on 4% of accounts (EVD-001), so CTRL-003 is Not Effective. That is GAP-002 (PR.AA-03, gap 2) and it maps to ISO A.8.5, SOC 2 CC6.1 and CIS 6. POL-003 statement 3 and STD-001 require MFA. The fix is CAP-003, a phased rollout with interim weekly review of admin sign-in alerts. Training (CAP-007) reduces the chance a password is given away in the first place.

## 3. Backups that were never restored

RISK-002 (same-building backup, never restored, impact 5) is addressed by CTRL-004 and CTRL-005. The backup log shows 28 of 30 nights succeeded (EVD-002) so CTRL-004 is Partially Effective, but CTRL-005 (restore test) does not exist, so it is Not Effective. Gaps: GAP-003 (PR.DS-11), GAP-025 and GAP-026 (RC.RP-01, RC.RP-03). Mapped to ISO A.8.13, SOC 2 A1.2 and A1.3, CIS 11. POL-004 requires an offsite immutable copy and quarterly restore tests. The fix is CAP-004. The offsite copy does not make an attack less likely; it shrinks the impact from days to about a day, which is why residual impact falls from 5 to 3.
