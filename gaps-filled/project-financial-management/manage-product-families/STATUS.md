task_code: PJT_MANAGE_PRODUCT_FAMILIES
task_name: Manage Product Families
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS, WRONG: audit-column sentence; DESC/START placeholders unused; template fixed; last re-test PFR on v1.0.1 PASS, no wrong sentence)
route: FSM CSV (PJT_PROJECT_PRODUCT_FAMILY + TRANSLATION), round-trip copy of an existing family under a new name and code; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_PF1 (100004744539827, own test); FSCRT_AA_GF_PFF (100004744540662, fresh F); FSCRT_AA_GF_PFR (100004743569062, re-test R (v1.0.1))
notes: PFM batch 13 (sitting 7, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); ProductFamilyCode = NAME. Fresh F PASS (WRONG: audit-column sentence; DESC/START placeholders unused). Template wording fixed in v1.0.1 after the fresh tests (one tester's report, same template): the sentence 'the audit columns are left empty (VERIFIED: Oracle accepts them empty)' was wrong (these exports have no audit columns) and the JBO-26041 audit note did not apply; DESC/START placeholders listed but unused; the NO ZIP retry folder added to Step 5; row_check wording for runs without columns. Re-tests: PFR on v1.0.1 PASS, no wrong sentence. Own read-back of all records in a new export at the end of the sitting: all present.
