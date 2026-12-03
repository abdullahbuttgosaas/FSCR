task_code: XLA_MANAGE_SUBLEDGER_APPLICATION_TRANSACTION_OBJECTS
task_name: Manage Subledger Application Transaction Objects
module: General Ledger
status: written
filled_by: SS
date: 03/12/2026
minutes_to_write: 8
minutes_to_test: 0
waiting_minutes: 0
fresh_claude_pass: not run (not loaded)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: own custom subledger application (FSCRT_SS_GF_SA2); a database table or view name for ObjectName
test_records: none created
notes: ObjectName must be a real database table/view; no Oracle-documented object for custom subledgers was found and cloud customers cannot create views. Any normal event class is refused without a transaction view (XLA_AB_INVALID_TRX_VIEW_NAME, ProcessId 4509827). Safe once Oracle documents an object name.
