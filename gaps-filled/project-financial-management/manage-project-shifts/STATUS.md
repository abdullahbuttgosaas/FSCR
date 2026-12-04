task_code: PJT_MANAGE_PROJECT_SHIFTS
task_name: Manage Project Shifts
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ZMM_SR_SHIFT + ORA_SHIFT_DETAIL + TRANSLATION), round-trip copy of a TIME shift without details; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_SH1 (100004743571230, own test); FSCRT_AA_GF_SHF (100004743571266, fresh F (v1.0.0))
notes: PFM batch 15 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); ShiftTypeCode TIME, ShiftDtlTypeCode NONE. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
