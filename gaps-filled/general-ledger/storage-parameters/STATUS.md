task_code: GL_MANAGE_STORAGE_PARAMETERS
task_name: Manage Storage Parameters
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 8
minutes_to_test: 5
waiting_minutes: 6
fresh_claude_pass: yes (SP1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: none
test_records: FSCRT_SS_GF_SP1 (4502980), FSCRT_SS_GF_SP1F (4503012)
notes: New rows only; Oracle's own rows (used by GL processes) are never sent. A test-named row is inert. Minutes approximate.
