task_code: EXM_MANAGE_EXPENSE_AUDIT_RULE_ASSIGNMENTS
task_name: Manage Expense Report Audit and Receipt Rule Assignments
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 7
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (EXM_RCPT_MANAGEMENT_RULE + ORA_EXM_RCPT_MANAGEMENT_RULE_ASSIGN) + REST hcmRestApi organizations BU check
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*); same rule file as EXM_MANAGE_RECEIPT_AND_NOTIFICATION_RULES (new own rule made in the same import)
test_records: GAPFILL_AB_E5_RA1 assigned to GAPFILL_AB_B15_BU1 (100004743500170, own test); GAPFILL_AB_E5_RA2F -> GAPFILL_AB_B15_BU2F (100004743497354, fresh F (v1.0.0)); GAPFILL_AB_E5_RA3R -> GAPFILL_AB_B15_BU5R (100004744457154, re-test R (v1.0.1))
notes: Expenses batch 05 (sitting 3). Own test: rule + assignment, 2 objects Completed successfully; rules 6 -> 7, assignments 2 -> 3, compare PASS. Round F (v1.0.0) PASS with no wrong sentence. The shared RUN wording (create RUN before the git check) and row-count wording were changed in v1.0.1 for all batch 05 skills, so round R ran: PASS, no wrong sentence. Suggestions NOT applied: '6 / 2 or more'; say why the builder key (BuName) and the compare key (BuName+RuleName) differ; ProcessIds are not in time order.
