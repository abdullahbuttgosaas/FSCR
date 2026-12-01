task_code: FUN_MANAGE_INTERCOMPANY_PERIOD_STATUS
task_name: Manage Intercompany Period Status
module: General Ledger
status: failed
filled_by: SS
date: 01/12/2026
minutes_to_write: 10
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: no
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES (own type), an intercompany calendar in FUN_MANAGE_INTERCOMPANY_SYSTEM_OPTIONS
test_records: period Dec-26 for FSCRT_SS_GF_ITR (4502967, accepted, not readable)
notes: Cause (proven): the import accepts the row (log: 1 processed, 0 failed) but it cannot be read back: the after-export of the task lists no row (added 0) and no REST resource exists (intercompanyPeriodStatuses 404). The system options have no intercompany calendar (UserPeriodSetName empty), which is the likely reason. Next step: test where the system options hold an intercompany calendar (a tester-owned environment), or confirm the row on the Manage Intercompany Period Status page; then run the fresh test.
