task_code: FA_MANAGE_DEPRECIATION_METHOD
task_name: Manage Depreciation Methods
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (GAPFILL_AB_F pass, no wrong sentence)
route: FSM CSV (FA_DEPRECIATION_METHOD header only, calculated straight-line)
depends_on: none
test_records: GAPFILL_AB_1, GAPFILL_AB_F
notes: method code max 12 characters (GUESS from table size), so test codes are PREFIX + 1 character; two flags take one letter Y/N; read_import_log prints a false IMPORT: FAIL (last total 0 rows): every object Completed successfully is the pass
