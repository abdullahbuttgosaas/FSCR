task_code: XLA_MANAGE_SUPPORTING_REFERENCE
task_name: Manage Supporting References
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (SR1F pass with 1 wrong sentence, fixed; SR1R pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing supporting reference to copy values from (application, entity, event class, source)
test_records: FSCRT_SS_GF_SR1 (4503428), FSCRT_SS_GF_SR1F (4503477), FSCRT_SS_GF_SR1R (4503513)
notes: Built by a builder agent. Disabled, balances not maintained, not used by any journal line rule. Minutes approximate.
