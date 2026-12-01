task_code: XLA_MANAGE_MAPPING_SET
task_name: Manage Mapping Sets
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (MS1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), round trip of a working mapping set
depends_on: an existing customer-owned mapping set to copy (application, chart, source)
test_records: FSCRT_SS_GF_MS1 (4503414), FSCRT_SS_GF_MS1F (4503475)
notes: Built by a builder agent. Not used by any account rule. Minutes approximate.
