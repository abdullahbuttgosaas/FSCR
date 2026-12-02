task_code: ORA_CML_SET_UP_ROUTES
task_name: Manage Routes
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare + REST
depends_on: none
test_records: GAPFILL_AB_CM2_RO1 (own test, 100004744521674); GAPFILL_AB_CM2_RO2F (fresh F v1.0.0, 100004743559672)
notes: Cost Management batch 02 (sitting 1). fresh import poll ended in a read timeout (no log saved); log fetched later by ProcessId: Completed successfully, 0 failed. Compares PASS (own: routes 3 -> 4; fresh: 4 -> 5; existing changed 0). REST landedCostRoutes count 1 (own and fresh), InactiveFlag False. Minutes are batch shares.
