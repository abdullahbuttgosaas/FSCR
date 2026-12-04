task_code: PJC_MANAGE_PURCHASING_ACCOUNT_RULES
task_name: Manage Purchasing Account Rules
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, no wrong sentence)
route: FSM CSV (XLA_ADR_RULE + DETAIL + TRANSLATION), round trip: copy of one working rule under a new code; read-back by second export
depends_on: an existing enabled account rule of the application with exactly one detail row and no condition rows (to copy)
test_records: GAPFILL_AB_PF17_PO1 (ProcessId 100004743574186); GAPFILL_AB_PF17_PO1F (100004743575828, fresh F)
notes: Batch 17. First import attempt failed before any process started (HTTP 400): the ZIP had been built from the export of the Payables sister task. Rebuilt from this task's own export: passed (ProcessId 100004743574186). Fresh test: Suggestions not applied: grep exit code note; note that earlier test rules show as 'no'.
