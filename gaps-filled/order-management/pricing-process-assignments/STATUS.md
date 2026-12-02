task_code: ORA_QP_MANAGE_PRICING_PROCESS_ASSIGNMENTS
task_name: Manage Pricing Process Assignments
module: Order Management
status: written
filled_by: AK
date: 2026-12-01
minutes_to_write: 6
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: not run (unsafe to test, not loaded)
route: FSM CSV (export only)
depends_on: an algorithm of your own (Manage Algorithms)
test_records: none (nothing loaded)
notes: Unsafe to test: an assignment makes a shared, seeded pricing operation run another algorithm for every user (no PREFIX operation exists), and the CSV import cannot remove it again (no delete; export has 0 rows, so no old value to restore). Safe with: an environment of your own, an operation only own test transactions use, or a proven way to remove the assignment. Export 100004743528063 (0 rows).
