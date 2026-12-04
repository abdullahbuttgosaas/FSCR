task_code: ORA_GMS_MANAGE_CATALOG_OF_FEDERAL_ASSISTANCE_PROGRAMS
task_name: Manage Assistance Listing Numbers
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 2
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ORA_GMS_GRANTS_FEDERAL_DOMESTIC_ASSISTANCE_PROGRAM + TRANSLATION), rows written in full; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_AL1 (100004743568577, own test); FSCRT_AA_GF_ALF (100004743570635, fresh F (v1.0.0))
notes: PFM batch 16 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); Agency `Test agency`. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
