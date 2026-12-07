task_code: PJF_MANAGE_PROJECT_NOTE_TYPE_MAPPING
task_name: Manage Project Note Type Mapping
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ORA_OBJECT_LOOKUP + ZMM_OBJECT_LOOKUP_MAPPING), rows written in full, ModuleId read from the export's object rows; read-back by second export
depends_on: PJF_MANAGE_PROJECT_NOTE_TYPES (own test note type FSCRT_AA_GF_PNT1)
test_records: FSCRT_AA_GF_OB1 (100004743598810, own test); FSCRT_AA_GF_OBF (100004744568974, fresh F (v1.0.0))
notes: PFM batch 20 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); object + mapping to note type FSCRT_AA_GF_PNT1 (ZMM_NOTE_TYPE), EnabledFlag Y. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
