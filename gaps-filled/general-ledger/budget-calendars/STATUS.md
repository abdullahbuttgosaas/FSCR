task_code: ORA_XCC_MANAGE_BUDGETS_CALENDARS
task_name: Manage Budget Calendars
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 10
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (CBR pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing 12-month calendar to copy
test_records: FSCRT_SS_GF_CA2 (4503452), FSCRT_SS_GF_CBR (4507099)
notes: Same calendar objects as Open First Period. Never assigned to a ledger or budget control. Minutes approximate.
