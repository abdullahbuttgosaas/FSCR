task_code: FUN_MANAGE_INTERCOMPANY_RECEIVABLES_ASSIGNMENT
task_name: Manage Intercompany Receivables Assignment
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 12
minutes_to_test: 8
waiting_minutes: 10
fresh_claude_pass: yes (RA1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES (own ENABLED type), a business unit, the system-option customer and memo line
test_records: try 1 with disabled ITR refused (4502979, nothing created); type FSCRT_SS_GF_IT2 (4502992, enabled) + mapping (4502997); fresh: type FSCRT_SS_GF_IT3 (4503018) + mapping (4503043)
notes: The type must be enabled (FUN_TRX_TYPE_NOT_FOUND otherwise). Enabled test types FSCRT_SS_GF_IT2 and IT3 now exist. Minutes approximate.
