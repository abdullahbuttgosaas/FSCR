# Changelog: Manage Cross Project Comparison Graph Types (GoSaaS gap fill)

- 1.0.0 (2026-12-01, AB): written after own test. CSV refused twice (ProcessId 100004744486066: FND-7103 AUTH invalid; ProcessId 100004743527509: ORA-01407), nothing changed (REST check); REST PATCH test-and-restore on TIMECARDS with marker GAPFILL_AB_PF6_GT1: RESTORE PASS.
- Fresh F `GAPFILL_AB_PF6_GT2F` (NONBILLABLE_COST): PASS, RESTORE PASS, export descriptions equal the first read. Wrong sentence reported: Step 3 said `.out` 'ends with HTTP 200'; it is the second-last line.
- 1.0.1 (2026-12-01, AB): Step 3 now says `patch_change.out` holds `HTTP 200` as the second-last line (`tail -2`).
- Fresh R `GAPFILL_AB_PF6_GT3R` (EFFORT) on 1.0.1: PASS, RESTORE PASS, no wrong sentence.
- Tester suggestions not applied: F: WRONG: Step 3 said .out ends with HTTP 200 (it is the second-last line) -> fixed v1.0.1, R re-test; suggestions: echo rc after exports; say 1 + 10 rows now normal; mkdir RUN. R: list scope_lookup_types.py in the GAPS placeholder; say 1 + 10 rows is normal now; PATCH calls are seconds apart (one minute is conservative); helper could refuse an old Description that already holds PREFIX
