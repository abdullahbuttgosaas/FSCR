task_code: PJT_MANAGE_PRODUCTS
task_name: Manage Products
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, WRONG: description said lookup codes read by REST; template fixed; last re-test PRR on v1.0.2 PASS, no wrong sentence)
route: FSM CSV (PJT_PROJECT_PRODUCT + TRANSLATION), rows written in full with the family code read from a read-only export of Manage Product Families; read-back by second export
depends_on: PJT_MANAGE_PRODUCT_FAMILIES (a test product family)
test_records: FSCRT_AA_GF_PR1 (100004743568020, own test); FSCRT_AA_GF_PRF (100004743567532, fresh F); FSCRT_AA_GF_PRR (100004743569492, re-test R (v1.0.2))
notes: PFM batch 14 (sitting 7, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); ProductFamilyCode = own test family. Fresh F PASS (WRONG: description said lookup codes read by REST). Template wording fixed in v1.0.1 after the fresh tests (one tester's report, same template): the sentence 'the audit columns are left empty (VERIFIED: Oracle accepts them empty)' was wrong (these exports have no audit columns) and the JBO-26041 audit note did not apply; DESC/START placeholders listed but unused; the NO ZIP retry folder added to Step 5; row_check wording for runs without columns. v1.0.2: the front-matter description said 'with lookup codes read live by REST' for a skill that reads no lookup (reported by the Products F tester; true for all rows-written skills of this template without lookups). Re-tests: PRR on v1.0.2 PASS, no wrong sentence. Own read-back of all records in a new export at the end of the sitting: all present.
