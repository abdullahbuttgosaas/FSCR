task_code: XLA_MANAGE_TRANSACTION_ACCOUNT_DEFINITION
task_name: Manage Transaction Account Definitions
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (TA1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), round trip of a working definition
depends_on: an existing transaction account definition to copy (application, chart, segment rules)
test_records: FSCRT_SS_GF_TA1 (4503471), FSCRT_SS_GF_TA1F (4503516)
notes: Built by a builder agent. New definitions are stored INCOMPLETE and are not assigned anywhere. Minutes approximate.
