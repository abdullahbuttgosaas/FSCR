task_code: PJF_MANAGE_NONLABOR_RESOURCES
task_name: Manage Nonlabor Resources
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 4
minutes_to_test: 12
waiting_minutes: 8
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_NON_LABOR_RESOURCE + ORG + TRANSLATION), rows written in full on an expenditure type with the Usages class; read-back by second export
depends_on: PJF_MANAGE_EXPENDITURE_TYPES (an own expenditure type with class USG, made by a round-trip copy with the class changed)
test_records: FSCRT_AA_GF_NL1 (100004743568602, try 1: PJF_NLR_EXP_TYPE_NOT_USAGES, type had classes OT/ST, nothing created); prerequisite FSCRT_AA_GF_ETU1 (100004743569773, refused: PJF_EXPTYPE_AT_LEAST_ONE_SET, source had no COMMON set, nothing created); prerequisite FSCRT_AA_GF_ETU2 (100004743570448, class USG, created); FSCRT_AA_GF_NL2 (100004743571336, own test); FSCRT_AA_GF_NLF (100004743572222, fresh F (v1.0.0))
notes: PFM batch 16 (sitting 8, AA). Earlier tries refused (see test_records); each cause proven by the Oracle message, fixed one thing at a time. Own test: Total Objects Failed 0 (the log reader prints a false IMPORT: FAIL for this object); second export: only the new rows added, removed 0, changed 0 (RESULT PASS); ExpenditureTypeName = own USG type, EquipmentResourceFlag N. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
