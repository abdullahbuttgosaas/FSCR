task_code: FA_MANAGE_BONUS_RULE
task_name: Manage Bonus Rules
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 5
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (BR1F pass, no wrong sentence)
route: FSM CSV (FA_BONUS_RULE + ORA_FA_BONUS_RATE)
depends_on: none
test_records: GAPFILL_AB_F1_BR1, GAPFILL_AB_F1_BR1F
notes: new set-based bonus rule with one rate row; export compare is the proof (no REST resource found)
