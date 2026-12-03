task_code: GL_MANAGE_SUSPENSE_ACCOUNTS
task_name: Manage Suspense Accounts
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 15
minutes_to_test: 10
waiting_minutes: 12
fresh_claude_pass: yes (SU1F pass with 1 wrong sentence, fixed; SU1R pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: journal-sources, journal-categories (test source and category)
test_records: rule JS1/JC1 (4504073), JS1F/JC1F (4507101), JS1R/JC1R (4507129)
notes: Rules are scoped to test-only journal sources/categories, so they touch only test journals. Minutes approximate.
