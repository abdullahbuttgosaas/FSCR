task_code: ORA_EXM_MANAGE_CUMULATIVE_MILEAGE_DETERMINANTS
task_name: Manage Cumulative Mileage Determinants
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 10
minutes_to_test: 10
waiting_minutes: 5
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS, re-test R2 (v1.0.2) PASS; final round found no wrong sentence)
route: FSM CSV (ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT, row written in full; empty export on a new environment) + REST organizations and standardLookups ORA_EXM_CUMUL_PERIOD
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*); no legal entity needed (LeName is stored empty)
test_records: GAPFILL_AB_B15_BU3 CURRENT (100004743497403, own test); GAPFILL_AB_B15_BU4F LAST_YEAR (100004743500372, fresh F (v1.0.0)); GAPFILL_AB_B15_BU5R LAST_TWO (100004743497464, re-test R (v1.0.1)); GAPFILL_AB_B15_BU1 LAST_THREE (100004743498767, re-test R2 (v1.0.2))
notes: Expenses batch 06 (sitting 3). Own test: an own legal entity name was also sent; the row was created with LeName empty, so the skill sends the business unit only (proved by rounds F, R, R2). The row also appears in ORA_EXM_MILEAGE_POLICY_DETERMINANT.csv (same data). read_import_log.py prints IMPORT: FAIL on success (last row total is a 0 rows line): the export compare is the proof. Round F (v1.0.0) PASS but reported unclear sentences: Step 1 example counts read as 'expect 0/0/1/0', and the log reader's exit code 1 (expected FAIL) was not mentioned. Fixed in v1.0.1; round R PASS, no wrong sentence. The audit-by-template tester then found the shared log line ('judges the last status line of each object') disagreed with Step 3; the line was corrected for this skill too (v1.0.2) and round R2 PASS, no wrong sentence. Suggestions NOT applied: note not to copy the local ZIP path; warn not to chain later commands with && after the reader (exit 1); make read_import_log.py judge by Total Objects Failed for this task.
