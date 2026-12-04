task_code: PJF_MANAGE_TRANSFER_PRICE_RULES
task_name: Manage Transfer Price Rules
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_TRANSFER_PRICE_RULE), row written in full with rule type, calculation method and basis read live (lookups PJF_TP_RULE_TYPE_CODE, PJF_TP_RULE_CALC_METHOD_CODE, PJF_TP_RULE_BASE_CODE); read-back by second export
depends_on: lookups PJF_TP_RULE_TYPE_CODE, PJF_TP_RULE_CALC_METHOD_CODE, PJF_TP_RULE_BASE_CODE
test_records: FSCRT_AA_GF_TPR1 (100004743567922, own test); FSCRT_AA_GF_TPRF (100004743569717, fresh F (v1.0.0))
notes: PFM batch 15 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); type L, method A (basis only), basis C, 100%. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
