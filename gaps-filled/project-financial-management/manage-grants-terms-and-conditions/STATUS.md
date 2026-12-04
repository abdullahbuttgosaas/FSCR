task_code: ORA_GMS_MANAGE_TERMS_AND_CONDITIONS
task_name: Manage Terms and Conditions
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ORA_GMS_GRANTS_TERMS_CATEGORY + ORA_GMS_GRANTS_TERMS_AND_CONDITIONS + 2 translations), category and one term written in full in one package; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_TC1 (100004743570249, own test); FSCRT_AA_GF_TCF (100004743568774, fresh F (v1.0.0))
notes: PFM batch 16 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); term NAME_T1, start 2026/01/01. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
