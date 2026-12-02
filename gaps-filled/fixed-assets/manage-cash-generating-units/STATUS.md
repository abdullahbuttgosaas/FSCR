task_code: FA_MANAGE_CASH_GENERATING_UNITS
task_name: Manage Cash Generating Units
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 6
fresh_claude_pass: yes (CG1F pass, 1 wrong sentence fixed in v1.0.1; CG2R pass, no wrong sentence)
route: FSM CSV (FA_CASH_GENERATING_UNIT), export compare read-back
depends_on: an asset book code (the import does not check it; no book exists here, so a PREFIX non-book code was used)
test_records: GAPFILL_AB_F4_CG1, GAPFILL_AB_F4_CG1F, GAPFILL_AB_F4_CG2R (DisabledFlag Y, book GAPFILL_AB_NOBOOK)
notes: the import accepts a book code that does not exist (VERIFIED); disabled test CGUs on a PREFIX non-book code cannot be mixed up with real data
