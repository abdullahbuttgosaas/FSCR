task_code: ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_ASSIGNMENTS
task_name: Manage Pricing Dimension Assignments for Revenue Management
module: Revenue Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 7
minutes_to_test: 6
waiting_minutes: 3
fresh_claude_pass: yes (F PASS)
route: FSM CSV
depends_on: none (uses a seeded structure name of key flexfield VRM, read live)
test_records: own GAPFILL_AB_RV5_DA1 (ProcessId 100004744539344); fresh GAPFILL_AB_RV5_DA2F (ProcessId 100004743567133)
notes: Batch 05. Inactive header only; document type rows not covered. The loader may not check that the structure instance exists (GUESS). Minutes are estimates.
