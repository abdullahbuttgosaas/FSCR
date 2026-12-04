task_code: PJO_MANAGE_SPREAD_CURVES
task_name: Manage Spread Curves
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS, no wrong sentence (suggestion: START unused); template fixed; last re-test SCR on v1.0.1 PASS, no wrong sentence)
route: FSM CSV (PJO_SPREAD_CURVE + TRANSLATION), round-trip copy of a predefined curve under a new name and code; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_SC1 (100004743566941, own test); FSCRT_AA_GF_SCF (100004744539934, fresh F); FSCRT_AA_GF_SCR (100004744540892, re-test R (v1.0.1))
notes: PFM batch 13 (sitting 7, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); SpreadCurveCode = NAME. Fresh F PASS (no wrong sentence (suggestion: START unused)). Template wording fixed in v1.0.1 after the fresh tests (one tester's report, same template): the sentence 'the audit columns are left empty (VERIFIED: Oracle accepts them empty)' was wrong (these exports have no audit columns) and the JBO-26041 audit note did not apply; DESC/START placeholders listed but unused; the NO ZIP retry folder added to Step 5; row_check wording for runs without columns. Re-tests: SCR on v1.0.1 PASS, no wrong sentence. Own read-back of all records in a new export at the end of the sitting: all present.
