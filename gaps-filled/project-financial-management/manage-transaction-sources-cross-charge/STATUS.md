task_code: PJF_CROSS_CHARGE_INDICATOR_ON_TRANSACTION_DOCUMENT_ENTRIES
task_name: Manage Project Transaction Sources: Cross-Charge Indicator
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS v1.0.0; template wording fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (PJF_TXN_SOURCE, DOC, DOC_ENTRY + 3 translations), round-trip copy of the predefined Oracle Fusion Projects source with PredefinedFlag=N and CcProcessFlag=Y on every entry; read-back by second export
depends_on: none (copies a predefined source)
test_records: FSCRT_AA_GF_TS1 (100004744522939, own test); FSCRT_AA_GF_TSF (100004744524105, fresh F (v1.0.0)); FSCRT_AA_GF_TSR (100004744521407, re-test R (v1.0.1))
notes: PFM batch 12 (sitting 6, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); row_check: 1 source, 11 documents, 13 entries with CcProcessFlag Y. Fresh F PASS on v1.0.0. Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled. Fresh R PASS on v1.0.1, no wrong sentence. Own read-back of all records in a new export: all present.
