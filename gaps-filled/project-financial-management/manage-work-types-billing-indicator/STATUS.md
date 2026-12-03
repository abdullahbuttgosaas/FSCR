task_code: PJF_MANAGE_BILLING_INDICATOR_ON_WORK_TYPES
task_name: Manage Work Types: Billing Indicator
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 9
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS v1.0.0; template wording fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (PJF_PROJECT_WORK_TYPE + ST + TRANSLATION), rows written in full with TpAmtTypeCode read live (lookup PJF_TP_AMT_TYPE_CODE); read-back by second export
depends_on: lookup PJF_TP_AMT_TYPE_CODE; set COMMON
test_records: FSCRT_AA_GF_WTB1 (100004744522845, try 1: JBO-27014 TpAmtTypeCode is required, nothing created); FSCRT_AA_GF_WTB2 (100004744520983, own test); FSCRT_AA_GF_WTBF (100004743559036, fresh F (v1.0.0)); FSCRT_AA_GF_WTBR (100004744519627, re-test R (v1.0.1))
notes: PFM batch 12 (sitting 6, AA). Earlier tries refused (see test_records); cause proven by the Oracle message and fixed one column at a time. Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); row_check: BillableCapitalizableFlag Y, TpAmtTypeCode COST_TRANSFER (F and R used REVENUE_TRANSFER). Fresh F PASS on v1.0.0. Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled. Fresh R PASS on v1.0.1, no wrong sentence. Own read-back of all records in a new export: all present.
