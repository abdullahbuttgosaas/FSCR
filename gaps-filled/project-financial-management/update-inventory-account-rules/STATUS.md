task_code: PJC_UPDATE_INVENTORY_ACCOUNT_RULES
task_name: Update Inventory Account Rules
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
test_records: GAPFILL_AB_PF17_CS1 (ProcessId 100004744542126); GAPFILL_AB_PF17_CS1F (100004743575917, fresh F)
notes: Batch 17. Copied from the only CST rule of the export (inventory valuation). First import attempt HTTP 400 (ZIP built from a sister task export), then passed. Fresh test: Suggestion not applied: say that a line starting with 'no' is normal (earlier test rules). Markdown newline after code fences fixed.
