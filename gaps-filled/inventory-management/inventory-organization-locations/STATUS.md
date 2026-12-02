task_code: PO_MANAGE_INVENTORY_ORG_LOCATIONS
task_name: Manage Inventory Organization Locations
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 9
minutes_to_test: 10
waiting_minutes: 8
fresh_claude_pass: yes (F and R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: an existing location of the COMMON set as template (read only)
test_records: FSCRT_HF_GF_LOC1, FSCRT_HF_GF_LOC1F, FSCRT_HF_GF_LOC1R
notes: Own test ProcessId 100004743519257; fresh tests 100004744477590 (F), 100004743520353 (R). Read back by export compare (existing changed 0) and REST: none (export compare only). Minutes are batch shares (tasks run in parallel).
