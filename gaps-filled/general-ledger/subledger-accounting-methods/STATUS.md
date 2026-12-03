task_code: XLA_MANAGE_ACCOUNTING_METHOD
task_name: Manage Accounting Methods
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 10
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (AM1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing user-defined method to copy
test_records: FSCRT_SS_GF_AM1 (4507108), FSCRT_SS_GF_AM1F (4507140)
notes: Disabled methods with no rule set assignment and no ledger. Minutes approximate.
