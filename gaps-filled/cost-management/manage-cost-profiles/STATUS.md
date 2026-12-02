task_code: CST_MANAGE_COST_PROFILES
task_name: Manage Cost Profiles
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: CST_MANAGE_VALUATION_STRUCTURES (own valuation structure); an existing cost component mapping group code (reference only)
test_records: GAPFILL_AB_CM2_CP1 (on GAPFILL_AB_CM2_VS1) (own test, 100004744525193); GAPFILL_AB_CM2_CP2F (on GAPFILL_AB_CM2_VS2F) (fresh F v1.0.0, 100004743560263)
notes: Cost Management batch 02 (sitting 1). fresh F PASS first try. Compares PASS (own: profiles 16 -> 17; fresh: 17 -> 18; existing changed 0). no REST resource (costProfiles HTTP 404). Minutes are batch shares.
