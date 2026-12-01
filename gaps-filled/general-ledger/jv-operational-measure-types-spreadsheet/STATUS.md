task_code: ORA_FIN_JV_OPERATIONAL_MEASURE_TYPES
task_name: Manage Operational Measure Types in Spreadsheet
module: General Ledger
status: failed
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 2
waiting_minutes: 4
fresh_claude_pass: no
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: Joint Venture Management functional area opted in (environment-wide)
test_records: none (FSCRT_SS_GF_MT2 refused, ProcessId 4503407, nothing created)
notes: Cause (proven): Oracle refuses the row with JV_FEATURE_DISABLED JV-6165262 'The Joint Venture Management functional area must be enabled to use this functionality'; after-export added 0. Opting in is environment-wide (not done). Next step: test where Joint Venture Management is opted in, with a new name, then run the fresh test.
