task_code: GL_MANAGE_JOURNAL_SOURCES
task_name: Manage Journal Sources
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 10
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (JS1F pass; wording fixed; JS1R pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: none
test_records: FSCRT_SS_GF_JS1 (4489745), FSCRT_SS_GF_JS1F (4489798), FSCRT_SS_GF_JS1R (4489838)
notes: Screen-option to column mapping is GUESS from column names. Minutes are approximate, from the batch time log.
