task_code: ORA_FUN_MANAGE_FISCAL_DOCUMENT_SEQUENCES
task_name: Manage Localization Document Numbering
module: General Ledger
status: written
filled_by: SS
date: 02/12/2026
minutes_to_write: 10
minutes_to_test: 0
waiting_minutes: 5
fresh_claude_pass: not run (no prefixed code fits)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: Brazil fiscal lookups (JG_BR_NOTA_FISCAL_MODEL, JLBR_PRINT_ORIENTATION)
test_records: none created (tries 4507113, 4507130 refused on length)
notes: SeriesCode max 12 characters or fewer, below the 12+ character FSCRT_SS_ prefix; safe with an agreed shorter test prefix.
