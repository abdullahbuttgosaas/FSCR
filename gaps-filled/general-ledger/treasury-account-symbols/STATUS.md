task_code: ORA_FV_MANAGE_TREASURY_ACCOUNT_SYMBOLS
task_name: Manage Treasury Account Symbols
module: General Ledger
status: written
filled_by: SS
date: 02/12/2026
minutes_to_write: 10
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: not run (parent cannot be created with the prefix)
route: FSM CSV import (FSCR Data Loader, task-routed); REST fedTreasuryAccountSymbols read-back
depends_on: a Federal Account Symbol (fedAccountSymbols; keys max 3 + 4 characters)
test_records: none created (try 4507159 skipped by Oracle)
notes: Succeeded can mean 0 rows here; read the log and REST. Safe with an approved test federal account symbol.
