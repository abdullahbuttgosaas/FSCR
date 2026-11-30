# Changelog: Manage Expense Report Audit Rules by Expense Templates and Types (GoSaaS gap fill)

- own test: `GAPFILL_AB_E6_ATR1 on GAPFILL_AB_B15_BU3 (TPL1/TYP1, 999999 USD)` ProcessId 100004743497378
- fresh F (v1.0.0): `GAPFILL_AB_E6_ATR2F on GAPFILL_AB_B15_BU4F (TPL2F/TYP2F)` ProcessId 100004743499463
- re-test R (v1.0.1): `GAPFILL_AB_E6_ATR3R on GAPFILL_AB_B15_BU5R (TPL3R/TYP3R)` ProcessId 100004743498856
- Version 1.0.1 is final. Round F (v1.0.0) PASS but reported that the shared log line ('judges the last status line of each object') disagreed with Step 3 (it judges the LAST row total and prints a false IMPORT: FAIL here). Line corrected in v1.0.1; round R PASS, no wrong sentence.
- Tester suggestions not applied: Step 3: say plainly 'the last A total line is the 0-row one; ignore it when 3 objects succeeded and 0 failed' (the 'counted inside another object' reason is a GUESS); show the builder's STOP text; counts will be higher than the example; let read_import_log.py judge by Total Objects Failed.
