task_code: PJT_MANAGE_SPRINTS
task_name: Manage Sprints
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, no wrong sentence; template fixed; last re-test SPR on v1.0.2 PASS, no wrong sentence)
route: FSM CSV (PT_PROJECT_SPRINT + TRANSLATION), rows written in full; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_SP1 (100004744539913, own test); FSCRT_AA_GF_SPF (100004744541557, fresh F); FSCRT_AA_GF_SPR (100004743567614, re-test R (v1.0.2))
notes: PFM batch 14 (sitting 7, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); StartDate and EndDate. Fresh F PASS (no wrong sentence). Template wording fixed in v1.0.1 after the fresh tests (one tester's report, same template): the sentence 'the audit columns are left empty (VERIFIED: Oracle accepts them empty)' was wrong (these exports have no audit columns) and the JBO-26041 audit note did not apply; DESC/START placeholders listed but unused; the NO ZIP retry folder added to Step 5; row_check wording for runs without columns. v1.0.2: the front-matter description said 'with lookup codes read live by REST' for a skill that reads no lookup (reported by the Products F tester; true for all rows-written skills of this template without lookups). Re-tests: SPR on v1.0.2 PASS, no wrong sentence. Own read-back of all records in a new export at the end of the sitting: all present.
