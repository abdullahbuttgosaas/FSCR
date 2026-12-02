task_code: WSH_MANAGE_SHIPPING_LOOKUPS
task_name: Manage Shipping Lookups
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 28/11/2026
minutes_to_write: 4
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none
test_records: FSCRT_HF_GF_WLK1, FSCRT_HF_GF_WLK1F
notes: Own test ProcessId 100004744443268; fresh tests 100004743468082 (F). Read back by export compare (existing changed 0) and REST: standardLookups/<type>/child/lookupCodes (count 1). Minutes are batch shares (5 tasks run in parallel).
