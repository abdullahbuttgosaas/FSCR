task_code: EXM_MANAGE_CASH_ADVANCE_POLICIES
task_name: Manage Cash Advance and Authorization Policies
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 9
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (EXM_ORG_SETTING + EXM_SETUP_OPTION; EXM_CASH_ADV_SETUP_AND_POLICY header only) + REST hcmRestApi organizations BU check
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*, Common Features) - business-unit task: first proved on an own test BU
test_records: GAPFILL_AB_B15_BU1 (ENABLE_REQUEST_ADVANCES + NUMBER_OPEN_CASH_ADVANCES) (100004743494963, own test); GAPFILL_AB_B15_BU2F (100004743493593, fresh F (v1.0.0)); GAPFILL_AB_B15_BU5R (100004743499003, re-test R (v1.0.1))
notes: Expenses batch 04 (sitting 2). Own try 1 (ProcessId 100004743492734, option row in EXM_CASH_ADV_SETUP_AND_POLICY.csv): setting created, option row skipped (0 rows). Try 2 (option row in EXM_SETUP_OPTION.csv) PASS: 2 objects Completed successfully, 1 row processed, 0 failed; export compare PASS (each file +1, only the own BU). Expenses accepts settings on an own test BU: proven. Round F (v1.0.0) PASS but reported an unclear Step 3 sentence (row count 'may show as a separate line'). Fixed in v1.0.1; round R (v1.0.1): PASS (57/75/57 -> 58/76/58), no wrong sentence. Suggestions NOT applied: list 'Total Objects Processed: 2'; note the option row is logged as 'Cash Advance Setup and Policy'.
