task_code: ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES
task_name: Manage General Ledger Encumbrance Carry Forward Rules
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 10
minutes_to_test: 8
waiting_minutes: 10
fresh_claude_pass: yes (CF1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing chart of accounts (referenced, not changed)
test_records: FSCRT_SS_GF_CF1 try 1 refused (4489896, nothing created), FSCRT_SS_GF_CF1 (4489905), FSCRT_SS_GF_CF1F (4489924)
notes: Header only tested; account filter lines are GUESS. ApplicationShortName must be GL (SQLGL gives JBO-27014 ChartOfAccountsId required). Minutes approximate.
