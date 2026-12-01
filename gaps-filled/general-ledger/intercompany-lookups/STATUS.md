task_code: FUN_MANAGE_APPLICATION_LOOKUP
task_name: Manage Intercompany Lookups
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 14
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (LT4F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), rows written in full
depends_on: none
test_records: FSCRT_SS_GF_LT2/C2 (REST probe, other FUN sub-module), LT3 refused (4502883, nothing created), FSCRT_SS_GF_LT4/C4 (4502891), FSCRT_SS_GF_LT4F/C4F (4502910)
notes: The task FSM export does not list user lookup types; proof is the import result plus REST read-back. GUESS: visible on the screen page (not checked). Minutes approximate.
