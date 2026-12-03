task_code: ORA_QP_MANAGE_PRICING_PROCESS_ASSIGNMENTS
task_name: Manage Pricing Process Assignments
module: Order Management
status: written
filled_by: AK
date: 2026-12-03
minutes_to_write: 10
minutes_to_test: 0
waiting_minutes: 2
fresh_claude_pass: not run (unsafe to test, not loaded)
route: FSM CSV (export only); REST pricingProcessAssignments read only
depends_on: an algorithm of your own (Manage Algorithms)
test_records: none (nothing loaded)
notes: Unsafe to test (re-judged in sitting 3): REST pricingProcessAssignments (VERIFIED) shows one seeded assignment for each of the 8 pricing operations, so a load re-points or doubles the algorithm of a shared seeded operation for every user (no PREFIX operation exists); an algorithm of your own is needed first and cannot be created here (no CSV task in this module; REST pricingAlgorithms/algorithms 404); the CSV import cannot remove an assignment and the task export has 0 rows, so there is no old value to restore. Safe with: an environment of your own, an operation only own test transactions use, or a proven way to remove the assignment. Exports 100004743528063 (0 rows).
