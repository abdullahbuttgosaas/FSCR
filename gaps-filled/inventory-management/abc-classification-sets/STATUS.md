task_code: INV_MANAGE_ABC_CLASSIFICATION_SETS
task_name: Manage ABC Classification Sets
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: an existing inventory organization (referenced)
test_records: FSCRT_HF_GF_ACS1, FSCRT_HF_GF_ACS1F
notes: Own test ProcessId 100004744473889; fresh tests 100004744478931 (F). Read back by export compare (existing changed 0) and REST: none (export compare only). Minutes are batch shares (tasks run in parallel).
