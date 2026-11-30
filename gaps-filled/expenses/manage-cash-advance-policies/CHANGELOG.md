# Changelog: Manage Cash Advance and Authorization Policies (GoSaaS gap fill)

- own test: `GAPFILL_AB_B15_BU1 (ENABLE_REQUEST_ADVANCES + NUMBER_OPEN_CASH_ADVANCES)` ProcessId 100004743494963
- fresh F (v1.0.0): `GAPFILL_AB_B15_BU2F` ProcessId 100004743493593
- re-test R (v1.0.1): `GAPFILL_AB_B15_BU5R` ProcessId 100004743499003
- Version 1.0.1 is final. Round F (v1.0.0) PASS but reported an unclear Step 3 sentence (row count 'may show as a separate line'). Fixed in v1.0.1; round R (v1.0.1): PASS (57/75/57 -> 58/76/58), no wrong sentence.
- Tester suggestions not applied: list 'Total Objects Processed: 2'; note the option row is logged as 'Cash Advance Setup and Policy'.
