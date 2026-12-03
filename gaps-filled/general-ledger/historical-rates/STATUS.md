task_code: GL_MANAGE_HISTORICAL_RATES
task_name: Manage Historical Rates
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 15
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (RT1F pass, status and read-back on 02/12)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: none
test_records: FSCRT_SS_GF_RT1 (4503501), FSCRT_SS_GF_RT1F (4504098)
notes: Only a new rate type with one disabled rule; no historical rate loaded for any ledger. Minutes approximate.
