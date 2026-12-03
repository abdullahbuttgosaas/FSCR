task_code: ORA_FIN_JV_MANAGE_ACCOUNT_SETS
task_name: Manage Joint Venture Account Sets
module: General Ledger
status: failed
filled_by: SS
date: 02/12/2026
minutes_to_write: 4
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: no
route: FSM CSV import (FSCR Data Loader, task-routed); REST jointVentureAccountSets exists (GET count 0)
depends_on: Joint Venture Management functional area enabled (environment-wide)
test_records: none (FSCRT_SS_GF_AS1 refused ProcessId 4507156 name too long; FSCRT_SS_GF_AS2 refused ProcessId 4507167 JV_FEATURE_DISABLED; nothing created)
notes: Cause (proven): try 2 passed the length checks and was refused with JV_FEATURE_DISABLED 'The Joint Venture Management functional area must be enabled to use this functionality'; after-export added 0 changed 0, REST count 0. Enabling it is an environment-wide opt-in (not done). Next step: test on an environment where Joint Venture Management is enabled (by its owner), with a new name.
