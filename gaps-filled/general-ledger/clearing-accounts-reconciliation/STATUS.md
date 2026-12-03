task_code: ORA_GL_MANAGE_CLEARING_ACCOUNTS_RECONCILIATION
task_name: Manage Clearing Accounts Reconciliation
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 15
minutes_to_test: 8
waiting_minutes: 10
fresh_claude_pass: yes (CR1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: a chart of accounts (structure instance code)
test_records: FSCRT_SS_GF_CR1 (upload dropped, nothing created), FSCRT_SS_GF_CR2 (4507186), FSCRT_SS_GF_CR1F (4507201)
notes: Disabled types starting 2099/12/31, no account filter. Matching rule code accepted but not confirmed from a lookup. Minutes approximate.
