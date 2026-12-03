task_code: CST_MANAGE_OVERHEAD_EXPENSE_POOLS
task_name: Manage Overhead Expense Pools
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: none
test_records: GAPFILL_AB_CM3_EP1 (own test, 100004744525262); GAPFILL_AB_CM3_EP2F (fresh F v1.0.0, 100004744521842)
notes: Cost Management batch 03 (sitting 2). No retries. Compares PASS (own: pools 10 -> 11; fresh: 11 -> 12; existing changed 0). no REST resource (expensePools, overheadExpensePools HTTP 404). Minutes are batch shares.
