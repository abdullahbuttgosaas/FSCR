task_code: EXM_MANAGE_EXPENSE_REPORT_AUDIT_RULES
task_name: Manage Expense Report Audit Selection Rules
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (EXM_AUDIT_RULE + ORA_EXM_AUDIT_RULE_ASSIGN, shared 5-file audit package) + REST hcmRestApi organizations BU check
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*); same package as ORA_EXM_MANAGE_EXPENSE_REPORT_AUDIT_RULES (new own rule made in the same import)
test_records: GAPFILL_AB_E5_AS1 assigned to GAPFILL_AB_B15_BU1 (100004743499028, own test); GAPFILL_AB_E5_AS2F -> GAPFILL_AB_B15_BU2F (100004743498444, fresh F (v1.0.0)); GAPFILL_AB_E5_AS3R -> GAPFILL_AB_B15_BU5R (100004743497414, re-test R (v1.0.1))
notes: Expenses batch 05 (sitting 3). Own test: rule + assignment, 2 objects Completed successfully; rules 8 -> 9, assignments 5 -> 6, compare PASS. Round F (v1.0.0) PASS but reported unclear sentences: '5-file package' vs '6 files', row counts not tied to file names, position of the '0 rows' log line. Fixed in v1.0.1 (plus mkdir RUN first). Round R (v1.0.1) PASS; it called two shared template sentences unclear (which 'audit columns'; approving 'the environment' when names are not printed): not wrong, kept as suggestions. Suggestions NOT applied: name the audit columns; say 'the shared test environment' in the approval line; list the log lines in log order; put row counts next to file names; echo rc after export/import; say 'STOP = do not import'.
