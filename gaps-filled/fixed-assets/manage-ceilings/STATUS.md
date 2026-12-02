task_code: FA_MANAGE_CEILING
task_name: Manage Ceilings
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (CL1F pass, no wrong sentence)
route: FSM CSV (ORA_FA_CEILING_TYPE + FA_CEILING)
depends_on: none
test_records: GAPFILL_AB_F1_CL1, GAPFILL_AB_F1_CL1F
notes: new set-based ceiling (DEPRN EXP CEILING, USD) with one limit row; export compare is the proof
