task_code: PJT_MANAGE_PROJECT_SCHEDULE_EXCEPTIONS
task_name: Manage Project Schedule Exceptions
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ZMM_SR_SCHEDULE_EXCEPTION + TRANSLATION), rows written in full; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_SE1 (100004743599079, own test); FSCRT_AA_GF_SEF (100004743599229, fresh F (v1.0.0))
notes: PFM batch 17 (sitting 9, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); whole day 2026/12/31, OFF_PERIOD, HOLIDAY. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
