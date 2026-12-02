task_code: INV_MANAGE_ABC_CLASSES
task_name: Manage ABC Classes
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 5
minutes_to_test: 10
waiting_minutes: 8
fresh_claude_pass: yes (F and R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: an existing inventory organization (referenced)
test_records: FSCRT_HF_GF_ABC1, FSCRT_HF_GF_ABC1F, FSCRT_HF_GF_ABC1R
notes: Own test ProcessId 100004744476644; fresh tests 100004744479119 (F), 100004744478345 (R). Read back by export compare (existing changed 0) and REST: none (export compare only). Minutes are batch shares (tasks run in parallel).
