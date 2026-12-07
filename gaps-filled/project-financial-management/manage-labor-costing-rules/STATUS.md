task_code: PJF_MANAGE_LABOR_COSTING_RULES
task_name: Manage Labor Costing Rules
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_LABOR_COSTING_RULE + overtime files), row written in full, costing method from lookup PJF_LABOR_COSTING_METHOD read live; read-back by second export
depends_on: lookup PJF_LABOR_COSTING_METHOD
test_records: FSCRT_AA_GF_LCR1 (100004744567837, own test); FSCRT_AA_GF_LCRF (100004744569052, fresh F (v1.0.0))
notes: PFM batch 17 (sitting 9, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); CostingMethod LABOR_RATES, no overtime rows. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
