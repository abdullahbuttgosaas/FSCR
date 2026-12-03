task_code: GL_MANAGE_GENERAL_LEDGER_DESCRIPTIVE_FLEXFIELDS
task_name: Manage General Ledger Descriptive Flexfields
module: General Ledger
status: written
filled_by: SS
date: 03/12/2026
minutes_to_write: 5
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: not run (not loadable safely)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: seeded flexfield parent row
test_records: none created (try 4509772 skipped)
notes: Same parent-row refusal as the subledger flexfield; export has 0 rows so flexfield codes are GUESS (GL_JE_HEADERS ...).
