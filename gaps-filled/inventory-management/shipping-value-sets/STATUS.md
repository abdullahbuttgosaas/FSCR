task_code: ORA_WSH_MANAGE_SHIPPING_VALUE_SETS
task_name: Manage Shipping Value Sets
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none
test_records: FSCRT_HF_GF_WVS1, FSCRT_HF_GF_WVS1F
notes: Own test ProcessId 100004743516232; fresh tests 100004743514568 (F). Read back by export compare (existing changed 0) and REST: valueSets (count 1). Minutes are batch shares (tasks run in parallel).
