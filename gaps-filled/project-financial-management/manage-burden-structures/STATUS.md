task_code: PJF_MANAGE_BURDEN_STRUCTURES
task_name: Manage Burden Structures
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 4
minutes_to_test: 9
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_BURDEN_STRUCTURE + cost base assignment + cost base cost code + cost base expenditure type), rows written in full; prerequisites read from read-only exports and lookup PJF_BURDEN_STRUCTURE_TYPE; read-back by second export
depends_on: PJF_MANAGE_BURDEN_COST_BASES, PJF_MANAGE_BURDEN_COST_CODES, PJF_MANAGE_EXPENDITURE_TYPES; lookup PJF_BURDEN_STRUCTURE_TYPE
test_records: FSCRT_AA_GF_BS1 (100004743570550, own test); FSCRT_AA_GF_BSF (100004743568807, fresh F (v1.0.0))
notes: PFM batch 16 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); Additive, own cost base, a test cost code, own expenditure type. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
