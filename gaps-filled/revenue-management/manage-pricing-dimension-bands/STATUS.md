task_code: ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_BANDS
task_name: Manage Pricing Dimension Bands for Revenue Management
module: Revenue Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 10
minutes_to_test: 7
waiting_minutes: 3
fresh_claude_pass: yes
route: FSM CSV
depends_on: manage-pricing-dimension-value-sets (own value set)
test_records: own GAPFILL_AB_RV2_BD1 (VRM_QUANTITY_BAND) + band Low (ProcessId 100004744537005); fresh GAPFILL_AB_RV2_BD2F (+ value set VS4F, ProcessId 100004744536503) (ProcessId 100004744538146); re-test R (v1.0.1) BD3R + VS7R, ProcessId 100004744538522 (VS7R 100004744535483), PASS
notes: Batch 02. Minutes are estimates (batch shares); sign-in not counted.
