task_code: FUN_MANAGE_LEDGER_BALANCING_OPTIONS
task_name: Manage Additional Intercompany Balancing and Clearing Options
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 20
minutes_to_test: 10
waiting_minutes: 15
fresh_claude_pass: yes (LB1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: journal-sources, journal-categories (test source and category), intercompany-balancing-rules (segment values)
test_records: JS1/JC1 try 1 failed (4504081), JS1/JC1 (4507092), JS1F/JC1F (4507136)
notes: Option rows scoped to test-only journal sources/categories. Minutes approximate.
