task_code: PJF_MANAGE_LABOR_COSTING_RULES
task_name: Manage Labor Costing Rules
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, wording fixed, fresh R PASS)
route: FSM CSV (PJF_LABOR_COSTING_RULE, rows written in full; the two overtime files stay header only); read-back by second export
depends_on: lookup PJF_LABOR_COSTING_METHOD (codes read live)
test_records: GAPFILL_AB_PF18_LC2 (ProcessId 100004743574260); GAPFILL_AB_PF18_LC1 (refused, 100004744542397); GAPFILL_AB_PF18_LCF (100004743574632, fresh F); GAPFILL_AB_PF18_LCR (100004744543156, fresh R)
notes: Batch 18. Try 1 (CostingMethod only) was refused: 'You must provide a value for the CostingMethod attribute' (ProcessId 100004744542397); try 2 passed with the lookup columns LookupType, LookupCode, Meaning also filled. Fresh test: F found a confusing code-name sentence and a counts sentence: fixed, R passed. Suggestions not applied: '0 or more rule rows'; rest_call can run from any folder.
