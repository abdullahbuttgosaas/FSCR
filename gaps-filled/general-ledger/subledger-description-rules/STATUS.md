task_code: XLA_MANAGE_DESCRIPTION_RULE
task_name: Manage Description Rules
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (DR1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), round trip of a working rule
depends_on: an existing description rule to copy (application and sources)
test_records: FSCRT_SS_GF_DR1 (4503409), FSCRT_SS_GF_DR1F (4503466)
notes: Built by a builder agent. Disabled rules, not used by any journal entry rule set. FSM counts 4 objects for 15 CSV rows. Minutes approximate.
