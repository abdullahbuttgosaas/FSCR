task_code: ORA_WIS_MANAGE_PRODUCTION_VALUE_SETS
task_name: Manage Production Value Sets
module: Manufacturing
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (FND_APP_FLEX_VALUE_SET + value); read-back export compare + REST valueSets
depends_on: none (Production ModuleId read live from lookup type ORA_WIS_CHARGE_TYPE)
test_records: GAPFILL_AB_MF1_VS1 / value GAPFILL_AB_MF1_V1 (own test, 100004744519741); GAPFILL_AB_MF1_VS2F / V2F (fresh F v1.0.0, 100004744521547)
notes: Manufacturing batch 01 (sitting 1). Made from the tested Maintenance value sets skill. Own test PASS first try (value sets 652 -> 653, values 3204 -> 3205, existing changed 0); fresh F PASS (653 -> 654). Minutes are batch shares.
