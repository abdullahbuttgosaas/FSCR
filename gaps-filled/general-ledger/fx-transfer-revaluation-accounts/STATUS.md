task_code: ORA_MANAGE_ACCOUNTS_FOR_FX_TRANSFER_AND_FX_REVALUATION_IN_SPREADSHEET
task_name: Manage Accounts for FX Transfer and FX Revaluation in Spreadsheet
module: General Ledger
status: written
filled_by: SS
date: 03/12/2026
minutes_to_write: 5
minutes_to_test: 0
waiting_minutes: 0
fresh_claude_pass: not run (not loaded)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: a ledger of our own
test_records: none created
notes: Rows keyed by Ledger + currency drive FX processing of that ledger; no prefixed ledger exists. Safe with a test ledger of our own.
