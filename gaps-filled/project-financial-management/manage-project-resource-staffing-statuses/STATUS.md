task_code: ORA_MANAGE_PROJECT_RESOURCE_STAFFING_STATUSES
task_name: Manage Project Resource Staffing Statuses
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ORA_PJR_PROJECT_RESOURCE_STAFFING_STATUS + TRANSLATION), row written in full with the system status read live (lookup PJR_ASSIGN_STATUS); read-back by second export
depends_on: lookup PJR_ASSIGN_STATUS
test_records: FSCRT_AA_GF_SS1 (100004743570535, own test); FSCRT_AA_GF_SSF (100004743571381, fresh F (v1.0.0))
notes: PFM batch 16 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); ObjectType ASSIGNMENT, system status RESERVED, InitialStatusFlag N. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
