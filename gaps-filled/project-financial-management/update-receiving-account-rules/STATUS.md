task_code: PJC_UPDATE_RECEIVING_ACCOUNT_RULES
task_name: Update Receiving Account Rules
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
test_records: GAPFILL_AB_PF17_RC1 (ProcessId 100004743573249); GAPFILL_AB_PF17_RC1F (100004744542952, fresh F)
notes: Batch 17. No rule of the export belongs to a separate receiving application; the rule was copied from the Purchasing (PO) application (GUESS: receipt accounting uses PO rules). First import attempt HTTP 400 (ZIP built from a sister task export), then passed. Fresh test: Suggestions not applied: grep exit code note; earlier test rules show as 'no'.
