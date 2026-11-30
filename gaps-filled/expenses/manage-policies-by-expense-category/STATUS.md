task_code: ORA_EXM_MANAGE_POLICIES_BY_EXPENSE_CATEGORY
task_name: Manage Policies by Expense Category
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS; final round found no wrong sentence)
route: FSM CSV (ORA_EXM_MISCELLANEOUS_POLICY; other 18 policy files header only) + REST expenseMiscPolicies read-back
depends_on: none (new miscellaneous policy in Draft, no lines, not assigned to an expense type)
test_records: GAPFILL_AB_E4_MP1 (Draft, no lines) (100004743493405, own test); GAPFILL_AB_E4_MP2F (Draft, no lines) (100004743492845, fresh F (v1.0.0))
notes: Expenses batch 04 (sitting 2). Own test PASS: 18 objects Completed successfully, 1 row processed, 0 failed; REST expenseMiscPolicies shows the policy in Draft; export compare PASS (miscellaneous policies 1 -> 2, other 18 files unchanged). Round F (v1.0.0): PASS, no wrong sentence (tester only remarked that '1 row on our first run' grows with each test, which the skill marks as the first run). Suggestions NOT applied: say 18 objects vs 19 CSVs (Cumulative Mileage Determinant prints no object line); say what --prefix is for; list MP2F under records that stay.
