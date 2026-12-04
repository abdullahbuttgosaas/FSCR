task_code: PJF_MANAGE_TRANSFER_PRICE_SCHEDULES
task_name: Manage Transfer Price Schedules
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, WRONG: worked example said IMPORT: PASS; template fixed; last re-test TPSR on v1.0.2 PASS, no wrong sentence)
route: FSM CSV (PJF_TRANSFER_PRICE_SCHEDULE + LINE), schedule header written in full without lines; read-back by second export
depends_on: none for a header (lines would need organizations and transfer price rules)
test_records: FSCRT_AA_GF_TPS1 (100004743567441, own test); FSCRT_AA_GF_TPSF (100004743569096, fresh F); FSCRT_AA_GF_TPSR (100004743567624, re-test R (v1.0.2))
notes: PFM batch 14 (sitting 7, AA). Own test: IMPORT PASS (log reader's false IMPORT: FAIL; Total Objects Failed 0); second export: only the new rows added, removed 0, changed 0 (RESULT PASS); start 2026/01/01, 0 lines. Fresh F PASS (WRONG: worked example said IMPORT: PASS). Template wording fixed in v1.0.1 after the fresh tests (one tester's report, same template): the sentence 'the audit columns are left empty (VERIFIED: Oracle accepts them empty)' was wrong (these exports have no audit columns) and the JBO-26041 audit note did not apply; DESC/START placeholders listed but unused; the NO ZIP retry folder added to Step 5; row_check wording for runs without columns. v1.0.2: the front-matter description said 'with lookup codes read live by REST' for a skill that reads no lookup (reported by the Products F tester; true for all rows-written skills of this template without lookups); the worked example's Import row said 'IMPORT: PASS, 1 row processed' where the log reader prints its false IMPORT: FAIL (reported by the Transfer Price Schedules F tester). Re-tests: TPSR on v1.0.2 PASS, no wrong sentence. Own read-back of all records in a new export at the end of the sitting: all present.
