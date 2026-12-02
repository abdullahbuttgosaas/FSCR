task_code: FA_MANAGE_FIXED_ASSETS_LOOKUPS
task_name: Manage Fixed Assets Lookups
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (LK1F pass, no wrong sentence)
route: FSM CSV (Financials generic lookup package), REST read-back
depends_on: an extensible FA lookup type (FA_MASS_ADD_PREPARE_RULES, level U)
test_records: GAPFILL_AB_F1_LK1, GAPFILL_AB_F1_LK1F (disabled codes)
notes: the task export stays empty even after the import; REST standardLookups is the proof
