task_code: PJF_MANAGE_BURDEN_SCHEDULES
task_name: Manage Burden Schedules
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 4
minutes_to_test: 12
waiting_minutes: 8
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_BURDEN_SCHEDULE + REVISION + TRANSLATION, 5 more files empty), rows written in full on an own burden structure, organization hierarchy read from the read-only business-unit options export; read-back by second export
depends_on: PJF_MANAGE_BURDEN_STRUCTURES (an own test structure, which needs PJF_MANAGE_BURDEN_COST_BASES, PJF_MANAGE_BURDEN_COST_CODES, PJF_MANAGE_EXPENDITURE_TYPES); project organization hierarchy of the BU options (read only)
test_records: FSCRT_AA_GF_BSC1 (100004744567958, no hierarchy columns: PJF_IRS_INVALID_ORG_HIERARCHY, nothing created); FSCRT_AA_GF_BSC2 (100004744567988, hierarchy without start organization: PJF_IRS_INVALID_START_ORG, nothing created); FSCRT_AA_GF_BSC3 (100004744568387, own test); FSCRT_AA_GF_BSCF (100004744568436, fresh F (v1.0.0))
notes: PFM batch 18 (sitting 9, AA). Earlier tries refused (see test_records); each cause proven by the Oracle message, fixed one thing at a time. Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); firm, structure FSCRT_AA_GF_BS1, version _V1 not ready to compile, no hierarchy (All Organizations). Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
