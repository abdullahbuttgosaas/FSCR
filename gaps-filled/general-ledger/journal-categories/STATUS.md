task_code: GL_MANAGE_JOURNAL_CATEGORIES
task_name: Manage Journal Categories
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 10
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (JC1F pass; wording fixed; JC1R pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: none
test_records: FSCRT_SS_GF_JC1 (4489746), FSCRT_SS_GF_JC1F (4489802), FSCRT_SS_GF_JC1R (4489831)
notes: New category adds a default line to every journal reversal criteria set (Oracle behaviour, new rows only). Minutes are approximate, from the batch time log.
