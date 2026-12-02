task_code: CST_MANAGE_COST_BOOKS
task_name: Manage Cost Books
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: none
test_records: GAPFILL_AB_CM2_BK1 (own test, 100004743560021); GAPFILL_AB_CM2_BK2F (fresh F v1.0.0, 100004744525218)
notes: Cost Management batch 02 (sitting 1). fresh import poll ended in a read timeout (no log saved); log fetched later by ProcessId: Completed successfully, 0 failed. Compares PASS (own: cost books 12 -> 13; fresh: 13 -> 14; existing changed 0). no REST resource (costBooks HTTP 404). Minutes are batch shares.
