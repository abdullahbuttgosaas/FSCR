task_code: ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_STRUCTURES
task_name: Manage Pricing Dimension Structures for Revenue Management
module: Revenue Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 12
minutes_to_test: 8
waiting_minutes: 4
fresh_claude_pass: yes
route: FSM CSV (key flexfield VRM) + REST keyFlexfields read-back
depends_on: manage-pricing-dimension-value-sets (own value set)
test_records: own GAPFILL_AB_RV2_ST1 / SG1 (disabled) (ProcessId 100004744532343); fresh GAPFILL_AB_RV2_ST2F / SG2F (+ value set VS3F, ProcessId 100004744534935) (ProcessId 100004744535368); re-test R (v1.0.1) ST3R + VS6R, ProcessId 100004744535512 (VS6R 100004744537148), PASS; R2 (v1.0.2) ST4R + VS8R, ProcessId 100004744535556 (VS8R 100004744537289), PASS
notes: Batch 02. Disabled structure with one segment on key flexfield VRM. Minutes are estimates (batch shares); sign-in not counted.
