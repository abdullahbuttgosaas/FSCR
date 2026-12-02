task_code: FA_MANAGE_FIXED_ASSETS_DESCRIPTIVE_FLEXFILEDS
task_name: Manage Fixed Assets Descriptive Flexfields
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 6
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (CX1F pass, no wrong sentence)
route: FSM CSV (descriptive flexfield package: new disabled context + one segment), export compare and REST deployment status
depends_on: a deployed FA flexfield (FA_BONUS_RULES) and a text value set
test_records: contexts GAPFILL_AB_F2_CX1, GAPFILL_AB_F2_CX1F (disabled) on FA_BONUS_RULES
notes: no deployment run, so no page changes; FA tables take ATTRIBUTE15; builder takes the parent row from REST when the export has none
