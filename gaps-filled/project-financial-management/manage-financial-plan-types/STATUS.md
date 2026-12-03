task_code: PJO_MANAGE_FINANCIAL_PLAN_TYPES
task_name: Manage Financial Plan Types
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-01
minutes_to_write: 6
minutes_to_test: 12
waiting_minutes: 8
fresh_claude_pass: yes (fresh F PASS v1.0.0; worked-example count and primary-forecast flags fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (PJO_FINANCIAL_PLAN_TYPE + TRANSLATION + PJO_PLAN_OPTION_GEN_OPT + EXCEL_OPT + SET_ASMT; 3 more files empty), round trip of a non-default plan type; read-back by second export
depends_on: a working non-default financial plan type (SOURCE) and reference set COMMON
test_records: FSCRT_AA_GF_FP1 (100004743530678, own test); FSCRT_AA_GF_FPF (100004744488636, fresh F (v1.0.0)); FSCRT_AA_GF_FPR (100004744490779, re-test R (v1.0.1))
notes: PFM batch 08 (sitting 4, AA). Own test PASS on the first try. Fresh F PASS v1.0.0; one out-of-date sentence (worked-example count) fixed and Step 3 now also sets the primary-forecast flags to N (v1.0.1); fresh R PASS v1.0.1 with no wrong sentence. Own read-back: FP1, FPF, FPR in a new export; FPR flags all N. FP1 and FPF keep the source's PrimaryCostForecastFlag Y (4 standard forecast types already have it Y; they are not default or approved).
