task_code: ORA_GMS_MANAGE_FUNDING_SOURCES
task_name: Manage Funding Sources
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS, no wrong sentence; template fixed; last re-test FSR on v1.0.1 PASS, no wrong sentence)
route: FSM CSV (ORA_GMS_GRANTS_FUNDING_SOURCE + TRANSLATION), round-trip copy of the predefined Internal source; read-back by second export
depends_on: none (internal source)
test_records: FSCRT_AA_GF_FS1 (100004744541291, own test); FSCRT_AA_GF_FSF (100004744540653, fresh F); FSCRT_AA_GF_FSR (100004743568127, re-test R (v1.0.1))
notes: PFM batch 13 (sitting 7, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); FundingSourceName = NAME, start 2026/01/01. Fresh F PASS (no wrong sentence). Template wording fixed in v1.0.1 after the fresh tests (one tester's report, same template): the sentence 'the audit columns are left empty (VERIFIED: Oracle accepts them empty)' was wrong (these exports have no audit columns) and the JBO-26041 audit note did not apply; DESC/START placeholders listed but unused; the NO ZIP retry folder added to Step 5; row_check wording for runs without columns. Re-tests: FSR on v1.0.1 PASS, no wrong sentence. Own read-back of all records in a new export at the end of the sitting: all present.
