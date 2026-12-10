task_code: ORA_GMS_MANAGE_INSTITUTIONS
task_name: Manage Institutions
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 4
minutes_to_test: 10
waiting_minutes: 7
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.1)
route: FSM CSV (institution + translation + institution location), rows written in full with an HR location read live by REST; read-back by second export
depends_on: an active HR location (read only, by REST)
test_records: FSCRT_AA_GF_IN1 (100004743605023, refused GMS_NO_INSTLOCATION, nothing created); FSCRT_AA_GF_IN2 (100004743605156, own test); FSCRT_AA_GF_INF (100004743603638) (stopped tester, not counted); FSCRT_AA_GF_IN2F (100004743613765, fresh F (v1.0.0)); FSCRT_AA_GF_IN2R (100004744580994, fresh R (v1.0.1))
notes: PFM batch 22 (sitting 11, AA). Earlier tries refused (see test_records); each cause proven by the Oracle message, fixed one thing at a time. Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); one primary location (award and billing), start 2026/01/01. The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS; tester reported: no wrong sentence reported by the tester; the owner found Step 4's 'VERIFIED in other tasks of this module' inaccurate (try 1 of this task proved it) and fixed it, so the skill was re-tested; fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
