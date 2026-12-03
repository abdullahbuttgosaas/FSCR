task_code: XLA_MANAGE_SUBLEDGER_ACCOUNTING_DESCRIPTIVE_FLEXFIELD
task_name: Manage Subledger Accounting Descriptive Flexfields
module: General Ledger
status: written
filled_by: SS
date: 03/12/2026
minutes_to_write: 6
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: not run (not loadable safely)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: seeded flexfield parent row (FND_APP_DESCRIPTIVE_FLEXFIELD)
test_records: none created (try 4509752 skipped)
notes: New context FSCRT_SS_GF_DF1 (disabled) skipped: 'Parent row is missing in file FND_APP_DESCRIPTIVE_FLEXFIELD.csv ... Row will be skipped' (status still shows Succeeded). Loading needs re-sending the seeded flexfield row = unsafe. Never deploy a flexfield.
