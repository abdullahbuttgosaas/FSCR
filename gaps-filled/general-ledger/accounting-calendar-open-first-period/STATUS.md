task_code: GL_MANAGE_ACCOUNTING_PERIODS
task_name: Open First Period
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 20
minutes_to_test: 10
waiting_minutes: 15
fresh_claude_pass: yes (CAR pass after wording fix; CA1F not run because of my 16-character name)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing 12-month calendar to copy
test_records: FSCRT_SS_GF_CA1 (4503417), FSCRT_SS_GF_CAR (4504071)
notes: Tests only the calendar definition this task imports; no period of any ledger was opened (unsafe on a shared environment). Minutes approximate.
