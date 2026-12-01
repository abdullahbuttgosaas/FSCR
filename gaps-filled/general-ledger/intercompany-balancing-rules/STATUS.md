task_code: FUN_MANAGE_INTERCOMPANY_BALANCING_RULES
task_name: Manage Intercompany Balancing Rules
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 12
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (IB1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), round trip of a working rule
depends_on: GL_MANAGE_JOURNAL_SOURCES, GL_MANAGE_JOURNAL_CATEGORIES (own source and category), an existing chart of accounts with IC accounts
test_records: rule for FSCRT_SS_GF_JS1 / JC1 (4502947), rule for FSCRT_SS_GF_JS1F / JC1F (4502963)
notes: Rules use only the test source and category, so they apply to no one else's journals. Minutes approximate.
