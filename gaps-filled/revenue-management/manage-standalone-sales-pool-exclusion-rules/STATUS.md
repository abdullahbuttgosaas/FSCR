task_code: ORA_VRM_MANAGE_STANDALONE_SALES_POOL_EXCLUSION_RULES
task_name: Manage Standalone Sales Pool Exclusion Rules
module: Revenue Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 8
minutes_to_test: 9
waiting_minutes: 4
fresh_claude_pass: yes
route: FSM CSV (group only; rule condition not loadable by CSV)
depends_on: none (seeded context VRM_AUTO_EXCLUSION_RULES is the parent)
test_records: own GAPFILL_AB_RV3_EX2 (group only) (ProcessId 100004744538035); fresh GAPFILL_AB_RV3_EX3F (ProcessId 100004744538206); re-test R (v1.0.1) GAPFILL_AB_RV3_EX4R, ProcessId 100004744537108, PASS
notes: Batch 03. Tested for the rule GROUP only. The rule condition (query row) fails in CSV with JBO-27020; create conditions on the screen. Group result and entity references untested. Minutes are estimates (batch shares); sign-in not counted.
