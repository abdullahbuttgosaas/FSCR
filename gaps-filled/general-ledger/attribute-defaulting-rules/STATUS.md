task_code: ORA_ATTRIBUTE_DEFAULTING_RULES
task_name: Attribute Defaulting Rules
module: General Ledger
status: failed
filled_by: SS
date: 03/12/2026
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 4
fresh_claude_pass: no (nothing loaded)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: entity group / target attribute codes (not readable by file or REST)
test_records: none created (tries 4509758, 4509775)
notes: Try 1 disabled mapping set FSCRT_SS_GF_AD1 'Succeeded' but 0 rows processed; try 2 FSCRT_SS_GF_AD2 Failed 'Insufficient data received from the service'. All 10 files are empty, so no working row to copy. Next step: one inactive rule made on the screen, then round trip it.
