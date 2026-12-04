task_code: PJT_MANAGE_PROJECT_SCHEDULES
task_name: Manage Project Schedules
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ZMM_SR_SCHEDULE + ORA_SCHEDULE_WORKDAY_PATTERNS + exceptions + TRANSLATION), round-trip copy of a one-pattern schedule pointed to an own pattern, exceptions left out; read-back by second export
depends_on: PJT_MANAGE_PROJECT_WORKDAY_PATTERNS (an own test pattern, which needs PJT_MANAGE_PROJECT_SHIFTS)
test_records: FSCRT_AA_GF_SCH1 (100004743568510, own test); FSCRT_AA_GF_SCHF (100004743568586, fresh F (v1.0.0))
notes: PFM batch 15 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); PatternName = own pattern, start 2026/01/01, 0 exceptions. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
