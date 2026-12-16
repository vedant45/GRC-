# Gap analysis summary (Module 4, exercise 4)

All 26 requirements are in the Gap Analysis tab (priority score = gap x linked risk's inherent score). Figures come from the recalculated workbook.

## Manager summary (one paragraph)

Northbeach is nowhere near its targets. Average maturity is 0.6 out of 4 against an average target of 2.8. The clinic is relatively strongest where something already exists, even if informal: it knows its vendors, it runs a nightly backup, and it now has a risk register (maturity 1 to 2 on those items). It is weakest in Detect and Respond, which both sit at 0, because there is no incident response plan, no alert review, and nobody knows when a breach must be reported to the OAIC. Do first: assign the breach decision-maker and write the incident response plan (a legal duty), switch on MFA for all staff, get an offsite backup and prove a restore, and encrypt the 30 laptops. Those are the CAPs with the earliest dates (CAP-006, CAP-003, CAP-004, CAP-005).

## Five biggest gaps and three biggest gaps linked to High risks

Eight requirements tie for the largest gap (3): GAP-004 data at rest, GAP-005 and GAP-015 incident response, GAP-007 and GAP-009 supplier programme and due diligence, GAP-019 training, GAP-024 notification, GAP-026 verified restores.

Ranked by priority score (gap x linked risk), the top five are GAP-004, GAP-005, GAP-015, GAP-019 (all 48) and then GAP-007, GAP-009 and GAP-026 (all 45, so the fifth place is a three-way tie). The three biggest gaps linked to High risks are GAP-004 (RISK-008), GAP-005/GAP-015 (RISK-007) and GAP-019 (RISK-009), all with a linked score of 16.

The lists are close but not the same, for two reasons. GAP-024 (notification) has a gap of 3 but is linked to RISK-013, scored 12, so it falls to eighth by score; I still treat it first because it is a legal duty (CAP-006 is Critical, due in 30 days). GAP-002 (MFA) has a gap of only 2 but is tied to a 16 risk, so it outranks several bigger gaps with lower-risk links. Gap size alone would have missed it.

## Targets

No target is 4. Target 3 (Defined: documented, consistently done, evidence exists) is right for a 50-person clinic. Five requirements have a target of 2 because the cost of reaching 3 outweighs the benefit: ID.AM-05, ID.RA-01, PR.PS-04, DE.CM-01 and DE.AE-02.

## Scored conservatively where the scenario is silent

GAP-007, GAP-009, GAP-013, GAP-022, GAP-023: no evidence seen, so current maturity 0. GAP-010, GAP-011, GAP-020: scored 1 because cloud vendors patch their own systems and the laptop count is known; see assumptions A2 and A4.

## Average maturity by CSF function

| Function | Current | Target | Requirements |
|---|---|---|---|
| Govern | 0.6 | 3.0 | 5 |
| Identify | 0.8 | 2.7 | 6 |
| Protect | 0.8 | 2.9 | 9 |
| Detect | 0.0 | 2.0 | 2 |
| Respond | 0.0 | 3.0 | 2 |
| Recover | 0.5 | 3.0 | 2 |
