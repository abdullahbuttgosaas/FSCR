task_code: ORA_GL_MANAGE_ACCOUNTING_AUTOMATION
task_name: Manage Accounting Automation
module: General Ledger
status: written
filled_by: SS
date: 01/12/2026
minutes_to_write: 10
minutes_to_test: 4
waiting_minutes: 6
fresh_claude_pass: no
route: FSM CSV import (not loaded as a change)
depends_on: the environment's single accounting automation setup row; an existing journal source or ledger
test_records: none (exclusion row alone, ProcessId 4502911, was not processed; nothing created)
notes: Unsafe to test: child rows (exclusions, notifications) are processed only with the environment's single Automate Accounting Setup row, which would have to be re-sent (an update of an existing shared record that drives everyone's automated accounting; forbidden by the pack rule). Safe way tried: exclusion of my own test source without the parent: accepted but not processed. Would be safe with an environment-owned setup or a REST resource for exclusions.
