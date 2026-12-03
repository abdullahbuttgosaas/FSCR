task_code: ORA_VRM_MANAGE_REVENUE_ITEM_GROUPS
task_name: Manage Item Groups for Revenue Management
module: Revenue Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 7
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (F PASS, no wrong sentence)
route: FSM CSV
depends_on: none
test_records: own GAPFILL_AB_RV4_IG1 (ProcessId 100004744538711); fresh GAPFILL_AB_RV4_IG2F (ProcessId 100004744532914)
notes: Batch 04. Item group assignments (items) not covered. Export after-poll timed out once; re-run into a new folder worked. Minutes are estimates (batch shares); sign-in not counted.
