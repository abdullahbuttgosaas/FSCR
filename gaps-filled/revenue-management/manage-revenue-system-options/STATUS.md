task_code: ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS
task_name: Manage System Options for Revenue Management
module: Revenue Management
status: written
filled_by: AB
date: 2026-12-03
minutes_to_write: 6
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: no (written, unsafe to test)
route: FSM CSV (one global row)
depends_on: an existing ledger (read live)
test_records: none
notes: Batch 05. Written (unsafe to test): uses up a permanent slot. The export is empty and the load would create the one global Revenue Management system options row for good (no delete by CSV, no REST); it cannot be put back. Safe on an environment we own or where the row exists (test-and-restore).
