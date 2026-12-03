task_code: GL_MANAGE_CLOSE_MONITOR_SETUP
task_name: Manage Close Monitor Setup
module: General Ledger
status: written
filled_by: SS
date: 03/12/2026
minutes_to_write: 5
minutes_to_test: 0
waiting_minutes: 0
fresh_claude_pass: not run (not loaded)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: a ledger set of our own (FSCRT_SS_GF_ prefix)
test_records: none created
notes: A row ties a ledger set to a contact person; no prefixed ledger set exists (ledgersLOV: 3 ledger sets, none ours). Adding a row on another ledger set changes its close monitor. Safe after creating a prefixed ledger set.
