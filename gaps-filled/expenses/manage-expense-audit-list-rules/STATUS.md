task_code: EXM_MANAGE_EXPENSE_AUDIT_LIST_RULES
task_name: Manage Expense Audit List Rules
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (EXM_AUDIT_LIST_RULE + assignment file header only)
depends_on: none (new rule, not assigned)
test_records: GAPFILL_AB_E2_ALR1 (100004743490859, own test); GAPFILL_AB_E2_ALR2F (100004743493180, fresh F (v1.0.0))
notes: Expenses batch 02 (sitting 1). Own test PASS: 1 row processed, 0 failed; export compare PASS (EXM_AUDIT_LIST_RULE 5 -> 6, assignments 3 -> 3). Never assigned (AB read-back: no GAPFILL row in ORA_EXM_AUDIT_LIST_RULE_ASSIGN). Round F (v1.0.0): PASS, no wrong sentence. Suggestions NOT applied (no wrong sentence): say plainly that earlier GAPFILL test rules raise the starting counts; quote the three Total Objects lines word for word; add a mkdir line for RUN.
