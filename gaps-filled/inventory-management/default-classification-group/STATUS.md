task_code: ORA_INV_DEFAULT_CLASSIFICATION_GROUP
task_name: Default Classification Group
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: an item catalog (referenced, the Default group's)
test_records: FSCRT_HF_GF_CG1; FSCRT_HF_GF_CG1F; FSCRT_HF_GF_CG1R
notes: Own test ProcessId 100004743570856; fresh tests F 100004743574099, R 100004743571835. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
