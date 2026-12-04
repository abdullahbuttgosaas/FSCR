task_code: ORA_MANAGE_SHIPPING_PROFILE_OPTIONS
task_name: Manage Shipping Profile Options
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 4
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: Shipping ModuleId read by REST (lookup ORA_WSH_ASN_STATUS)
test_records: FSCRT_HF_GF_SPO1; FSCRT_HF_GF_SPO1F; FSCRT_HF_GF_SPO1R
notes: Own test ProcessId 100004743571619; fresh tests F 100004743574132, R 100004743573220. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
