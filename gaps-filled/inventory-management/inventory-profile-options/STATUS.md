task_code: INV_MANAGE_INVENTORY_PROFILE_OPTIONS
task_name: Manage Inventory Profile Options
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: Inventory ModuleId read by REST (lookup INV_LPN_CONTEXT)
test_records: FSCRT_HF_GF_IPO1; FSCRT_HF_GF_IPO1F; FSCRT_HF_GF_IPO1R
notes: Own test ProcessId 100004743573072; fresh tests F 100004743571804, R 100004743571851. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
