task_code: PJB_MANAGE_INTERCOMPANY_BILLING_INDICATOR_ON_INVOICE_METHODS
task_name: Manage Invoice Methods: Intercompany Billing Indicator
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS v1.0.0; template wording fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (ORA_PJB_BILLING_METHOD + ASSIGNMENTS + TRANSLATION), round-trip copy of a working invoice method with IntercompanyMethod=Y; read-back by second export
depends_on: a working invoice method to copy
test_records: FSCRT_AA_GF_IMI1 (100004744520786, own test); FSCRT_AA_GF_IMIF (100004744519586, fresh F (v1.0.0)); FSCRT_AA_GF_IMIR (100004744521394, re-test R (v1.0.1))
notes: PFM batch 11 (sitting 6, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); row_check: IntercompanyMethod Y, BillMethodFlag I. Fresh F PASS on v1.0.0. Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled. Fresh R PASS on v1.0.1, no wrong sentence. Own read-back of all records in a new export: all present.
