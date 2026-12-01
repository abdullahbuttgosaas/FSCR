task_code: GL_MANAGE_PROCESSING_SCHEDULES
task_name: Manage Processing Schedules
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 8
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (PS1F pass; its one 'wrong' claim was checked and is outdated: inspect_export.py hides user-name values)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing accounting calendar (referenced, not changed)
test_records: FSCRT_SS_GF_PS1 (4489826), FSCRT_SS_GF_PS1F (4489870)
notes: Test schedules disabled. 16-character name also loaded. Minutes approximate.
