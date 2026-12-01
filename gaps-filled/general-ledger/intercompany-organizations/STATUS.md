task_code: FUN_MANAGE_INTERCOMPANY_ORGANIZATIONS
task_name: Manage Intercompany Organizations
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 10
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (IO1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing legal entity and business unit (referenced, not changed)
test_records: FSCRT_SS_GF_IO1 (4503007), FSCRT_SS_GF_IO1F (4503035)
notes: Test organizations disabled. Ledger association file not loaded (GUESS). Minutes approximate.
