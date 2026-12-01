task_code: XLA_MANAGE_ACCOUNT_RULE
task_name: Manage Account Rules
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (AR1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), round trip of a working rule
depends_on: an existing account rule without conditions to copy
test_records: FSCRT_SS_GF_AR1 (4503463), FSCRT_SS_GF_AR1F (4503514)
notes: Built by a builder agent. Disabled rules (EnabledFlag N kept), not used by any rule set. Minutes approximate.
