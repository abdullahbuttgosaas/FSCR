task_code: ORA_EXM_MANAGE_EXPENSE_REPORT_AUDIT_RULES
task_name: Manage Expense Report Audit Rules
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, re-test R PASS on v1.0.1; final round found no wrong sentence)
route: FSM CSV (audit rule package: EXM_AUDIT_RULE + 4 assignment / expense type rule files, header only)
depends_on: none (new rule, not assigned to any business unit)
test_records: GAPFILL_AB_E2_AR1 (100004744454232, own test); GAPFILL_AB_E2_AR2F (100004743494047, fresh F (v1.0.0)); GAPFILL_AB_E2_AR3R (100004744454745, re-test R (v1.0.1))
notes: Expenses batch 02 (sitting 1). Own test PASS: 1 row processed, 0 failed; export compare PASS (EXM_AUDIT_RULE 5 -> 6, every assignment file unchanged). No REST resource (assessment: guessed names 404). Rule SELECTION_RULE, random audit 1 percent, other criteria N; never assigned (AB read-back: no GAPFILL row in ORA_EXM_AUDIT_RULE_ASSIGN). Round F (v1.0.0) PASS but reported a wrong sentence: Step 3 said a progress line 'may come first' (it came after the status line); also unlabelled worked-example counts. Fixed in v1.0.1; round R (v1.0.1): PASS, no wrong sentence. Suggestions NOT applied (no wrong sentence): say plainly that earlier GAPFILL test rules raise the starting counts; quote the three Total Objects lines word for word; add a mkdir line for RUN.
