task_code: INV_MANAGE_INVENTORY_TRANSACTION_SOURCES_AND_TYPES
task_name: Manage Inventory Transaction Sources and Types
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none
test_records: FSCRT_HF_GF_TST1, FSCRT_HF_GF_TST1F
notes: Own test ProcessId 100004743513746; fresh tests 100004743517352 (F). Read back by export compare (existing changed 0) and REST: inventoryTransactionTypes (count 1). Minutes are batch shares (tasks run in parallel).
