task_code: ORA_FV_MANAGE_FEDERAL_GROUPS
task_name: Manage Federal Groups
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 10
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (FG1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed); REST fedGroups read-back
depends_on: an account value set
test_records: FSCRT_SS_GF_FG1 (4507151), FSCRT_SS_GF_FG1F (4507165)
notes: No disable flag; test groups stay listed and must never be used in federal budget setup. Minutes approximate.
