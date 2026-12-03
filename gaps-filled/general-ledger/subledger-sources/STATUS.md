task_code: XLA_MANAGE_SOURCES
task_name: Manage Sources
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 15
minutes_to_test: 10
waiting_minutes: 12
fresh_claude_pass: yes (SO1F pass with 1 wrong sentence, fixed; SO1R pass, 2 descriptive slips fixed)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing source of the wanted data type as template
test_records: FSCRT_SS_GF_SO1 (4504074), FSCRT_SS_GF_SO1F (4507105), FSCRT_SS_GF_SO1R (4507135)
notes: New sources are disabled catalog entries; unused by any accounting rule. Minutes approximate.
