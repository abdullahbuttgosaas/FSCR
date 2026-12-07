task_code: PJF_MANAGE_BURDEN_OPTIONS_ON_PROJECT_TYPES
task_name: Manage Project Types: Burdening Options
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 2
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_PROJECT_TYPE + PJF_CLASS_CATEGORY + PJF_PROJECT_TYPE_TRANSLATION), round-trip copy of an own project type under a new name with BurdenCostFlag Y and a burden schedule; read-back by second export
depends_on: PJF_MANAGE_BURDEN_SCHEDULES (own test schedule FSCRT_AA_GF_BSC3)
test_records: FSCRT_AA_GF_PTBO1 (100004744568795, own test); FSCRT_AA_GF_PTBOF (100004743601965, fresh F (v1.0.0))
notes: PFM batch 20 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); BurdenCostFlag Y, schedule FSCRT_AA_GF_BSC3, billing N. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
