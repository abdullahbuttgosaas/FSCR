task_code: GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE
task_name: Manage Statistical Units of Measure
module: General Ledger
status: written
filled_by: SS
date: 26/11/2026
minutes_to_write: 12
minutes_to_test: 0
waiting_minutes: 4
fresh_claude_pass: no
route: FSM CSV import (not loaded)
depends_on: a chart of accounts and a test-owned natural account value without a unit
test_records: none
notes: Unsafe to test: the unit attaches to an existing account value of a shared chart of accounts; every statistical journal on that account would use it and the CSV route cannot remove it. Safe way tried: create an own FSCRT_ value first - impossible, the test chart's account value set allows 4 characters and no account value set on the environment allows 15 or more (REST valueSets query, count 0). Would be safe with a tester-owned chart of accounts or an account value set that accepts a test-prefix value.
