# Framework reference check (Module 7, exercise 1)

The course says to confirm each mapping against an official source before presenting it as fact. This is an honest log of what I did on 2026-12-16 and what is still open. **Treat the mapping as a starting point, not as certified.**

## What I did

I searched for public listings of NIST CSF 2.0, ISO/IEC 27001:2022 Annex A, the AICPA 2017 Trust Services Criteria (points of focus revised 2022) and CIS Controls v8. I could read official NIST and OAIC pages in search results, but ISO and AICPA publish their text behind paywalls or downloads, so for those I relied on public listings by third parties that mirror the control numbers and titles.

## What was confirmed against a public listing

| Framework | Confirmed this session | Source type |
|---|---|---|
| NIST CSF 2.0 | PR.AA-01, PR.AA-03, PR.AA-05, PR.AA-06, GV.SC-06 wording and ID; functions and categories (GV, ID, PR, DE, RS, RC; PR.AA, PR.AT, PR.DS, PR.PS, RC.RP exist) | Mirror of the CSF 2.0 Core (opensecurityarchitecture.org) and nist.gov FAQs |
| ISO/IEC 27001:2022 | A.5.1, A.5.15, A.5.16, A.5.18, A.5.19, A.8.24; 93 controls in 4 themes | Public control listings |
| SOC 2 (2017 TSC) | CC5.3, CC6.1 to CC6.4, CC7.1, CC7.3, CC7.4, A1.2, A1.3 | Public criteria listings |
| CIS Controls v8 | 18 controls; Control 6 Access Control Management; Control 15 Service Provider Management | cisecurity.org and a copy of the v8 guide contents |
| Privacy Act NDB scheme | Assessment of a suspected eligible data breach must be done expeditiously, with reasonable steps to finish within 30 days; notify individuals and the OAIC as soon as practicable for an eligible breach; APP 11 | oaic.gov.au pages |

## What is NOT independently re-confirmed (mark "to verify")

NIST: GV.RR-02, GV.PO-01, GV.SC-01, GV.SC-04, ID.AM-01, -02, -05, ID.RA-01, -05, ID.IM-04, PR.AT-01, PR.DS-01, PR.DS-11, PR.PS-02, PR.PS-04, DE.CM-01, DE.AE-02, RS.MA-01, RS.CO-02, RC.RP-01, RC.RP-03. These come from the course list and my own knowledge of the CSF 2.0 Core, and my wording is a paraphrase.
ISO: A.5.17, A.5.24, A.6.3, A.7.2, A.8.5, A.8.8, A.8.13 (and A.8.1, A.5.10 used in policy traceability).
SOC 2: CC1.4, CC2.2, CC6.7, CC9.2. CIS: 3, 5, 7, 11, 14, 17.

The Compliance Mapping tab column K records, for every row, whether it was cross-checked or is still to verify.

## Changes I made to the course mapping

None to the reference numbers. Two notes:

1. CTRL-006 laptop encryption could also map to ISO A.8.1 (user endpoint devices). I left the course mapping and listed A.8.1 in POL-007's traceability only.
2. Where a control only partly satisfies a requirement I recorded "Partial" in the Coverage column (for example CTRL-004 against PR.DS-11, because it creates backups but does not test them, and CTRL-002 against PR.AA-05, because it covers removal but not periodic review).

## A course inconsistency I fixed

Lesson 8.1 says the leaver problem shows up as "RISK-003, CTRL-002 and GAP-002". But GAP-002 in Module 4 is MFA (PR.AA-03). I created the leaver gap as **GAP-017** (PR.AA-05), kept GAP-002 for MFA, and used GAP-017 everywhere for the leaver story.

## Do next, in real work

Check each "to verify" row against the official NIST CSF 2.0 Reference Tool, the ISO/IEC 27001:2022 text, the AICPA TSC document and the CIS Controls v8 guide, and look at published crosswalks from those bodies.
