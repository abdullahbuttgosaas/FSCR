task_code: PJS_MANAGE_CROSS_PROJECT_COMPARISON_GRAPH_TYPES
task_name: Manage Cross Project Comparison Graph Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 10
minutes_to_test: 10
waiting_minutes: 8
fresh_claude_pass: yes (fresh F PASS on v1.0.0 with one wrong sentence, fixed in v1.0.1; fresh R PASS on v1.0.1, no wrong sentence)
route: REST test-and-restore: PATCH standardLookups/PJS_CROSS_PROJECT_CONTENT/child/lookupCodes/<CODE> (Description), then the old value back; FSM CSV refuses this system-level type (FND-7103 / ORA-01407)
depends_on: none (seeded system lookup type PJS_CROSS_PROJECT_CONTENT, CustomizationLevel S: no new codes)
test_records: TIMECARDS description + marker GAPFILL_AB_PF6_GT1, restored (own test, 2026-12-01 19:59-20:00); GAPFILL_AB_PF6_GT2F (fresh F v1.0.0: NONBILLABLE_COST changed and restored, RESTORE PASS); GAPFILL_AB_PF6_GT3R (fresh R v1.0.1: EFFORT changed and restored, RESTORE PASS). No record is left changed.
notes: PFM batch 06 (sitting 3). CSV try 1 (ProcessId 100004744486066): FND-7103 'value AUTH for attribute REST Access Secured is invalid' on the unchanged type row (JBO-27024, 0 rows processed); REST check: nothing changed. CSV try 2 (ProcessId 100004743527509): RestAccessSecured empty -> ORA-01407 cannot update to NULL, 0 rows; nothing changed. Try 3, REST: PATCH TIMECARDS Description + ' GAPFILL_AB_PF6_GT1' HTTP 200 at 19:59; GET shows it; PATCH old Description HTTP 200 at 20:00. restore_check.py: changed by the test ['TIMECARDS'] only; restored == before for all 10 codes (7 fields); type row unchanged: RESTORE PASS. Export after: 10 codes, TIMECARDS description equals the first read. Fresh tester notes (suggestions only, NOT applied): F: WRONG: Step 3 said .out ends with HTTP 200 (it is the second-last line) -> fixed v1.0.1, R re-test; suggestions: echo rc after exports; say 1 + 10 rows now normal; mkdir RUN. R: list scope_lookup_types.py in the GAPS placeholder; say 1 + 10 rows is normal now; PATCH calls are seconds apart (one minute is conservative); helper could refuse an old Description that already holds PREFIX
