task_code: PJF_MANAGE_ACTION_CONTROLS
task_name: Manage Action Controls
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.1)
route: FSM CSV (PJF_CONTROL_ACTION_RULES), row written in full on an own source application; read-back by second export
depends_on: PJF_MANAGE_SOURCE_APPLICATIONS (own source application code FSCRT_AA_GF_SA1)
test_records: FSCRT_AA_GF_SA1 (100004743605003, own test); action control on existing own source application FSCRT_AA_GF_SAF (ACF tester, ProcessId 100004743605319) (stopped tester, not counted); FSCRT_AA_GF_AC2F (100004744583038, fresh F (v1.0.0)); FSCRT_AA_GF_AC2R (100004743616024, fresh R (v1.0.1))
notes: PFM batch 21 (sitting 11, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); action UPDATE_PROJECT_NUMBER on source application FSCRT_AA_GF_SA1, start 2026/01/01. The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS; tester reported: Placeholders said 'Pick a NAME that does not exist yet', but NAME must already exist as a source application (Step 2 checks it; only the action control must be new); 'held 0 rows before the test' read as the expected count; fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
