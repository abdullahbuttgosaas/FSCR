task_code: XLA_MANAGE_JOURNAL_LINE_RULE
task_name: Manage Journal Line Rules
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 20
minutes_to_test: 12
waiting_minutes: 15
fresh_claude_pass: yes (JL1F pass with 1 wrong sentence, fixed; JL1R pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing line rule to copy
test_records: FSCRT_SS_GF_JL1 (4503461), FSCRT_SS_GF_JL1F (4503509), FSCRT_SS_GF_JL1R (log: 3/3 objects; compare PASS)
notes: JL1R read back on 02/12 (26 rows, 0 existing changed). Minutes approximate.
