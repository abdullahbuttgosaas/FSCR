task_code: AR_MANAGE_CUSTOMER_PAYING_RELATIONSHIP_ASSIGNMENTS
task_name: Manage Customer Paying Relationship Assignments
module: Receivables
status: written
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 0
waiting_minutes: 2
fresh_claude_pass: n/a (unsafe to test)
route: FSM CSV task import (AR_PAY_REL_ASSIGNMENTS.csv), written only
depends_on: a customer hierarchy tree structure
test_records: none (not loaded)
notes: Unsafe: an assignment switches paying relationships on for a whole customer hierarchy type across the environment; no own-record key, no delete by CSV.
