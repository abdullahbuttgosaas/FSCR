task_code: INV_MANAGE_ABC_ASSIGNMENT_GROUPS
task_name: Manage ABC Assignment Groups
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 7
minutes_to_test: 9
waiting_minutes: 9
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: INV_MANAGE_ABC_CLASSES (own class); INV_MANAGE_ABC_CLASSIFICATION_SETS (own set, same organization)
test_records: FSCRT_HF_GF_AAG1; FSCRT_HF_GF_AAG1F; FSCRT_HF_GF_AAG1R
notes: Own test ProcessId 100004744491673; fresh tests F 100004744492166, R 100004744491765. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
