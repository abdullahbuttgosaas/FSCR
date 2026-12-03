task_code: PJF_MANAGE_BILLING_INDICATOR_ON_PROJECT_TYPES
task_name: Manage Project Types: Billing Indicator
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS v1.0.0; template wording fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (PJF_PROJECT_TYPE + TRANSLATION; class categories dropped), round-trip copy of a plain COMMON project type with EnableBillingFlag=Y; read-back by second export
depends_on: a plain project type in set COMMON
test_records: FSCRT_AA_GF_PTB1 (100004744523171, own test); FSCRT_AA_GF_PTBF (100004744524116, fresh F (v1.0.0)); FSCRT_AA_GF_PTBR (100004744523632, re-test R (v1.0.1))
notes: PFM batch 11 (sitting 6, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); row_check: EnableBillingFlag Y, set COMMON. Fresh F PASS on v1.0.0. Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled. Fresh R PASS on v1.0.1, no wrong sentence. Own read-back of all records in a new export: all present.
