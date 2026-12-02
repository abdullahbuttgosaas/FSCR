task_code: ORA_MNT_MANAGE_MAINTENANCE_VALUE_SETS
task_name: Manage Maintenance Value Sets
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 and R v1.0.1 passed; R reported no wrong sentence)
route: FSM CSV (FND_APP_FLEX_VALUE_SET + value); read-back export compare + REST valueSets
depends_on: none (Maintenance ModuleId read live from lookup type ORA_MNT_WO_SUB_TYPE)
test_records: GAPFILL_AB_M1_VS1 / value GAPFILL_AB_M1_V1 (own test, 100004743537440); GAPFILL_AB_M1_VS2F / V2F (fresh F v1.0.0, 100004744495360); GAPFILL_AB_M1_VS3R / V3R (R v1.0.1, 100004744494544); also VS5F (100004744496032) made by the DFF fresh tester as its prerequisite
notes: Maintenance batch 02 (sitting 1). Minutes are batch shares. Versions: 1.0.0 fresh F PASS; 1.0.1 (wording: the four related/table/view files may hold rows in the export but get none in the package; one row per file in the compare) R PASS with no wrong sentence. Own test PASS first try; every compare RESULT: PASS (existing changed 0). The first export try gave HTTP 500 (Oracle side); the second worked.
