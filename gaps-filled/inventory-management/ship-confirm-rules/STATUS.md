task_code: WSH_MANAGE_SHIP_CONFIRM_RULES
task_name: Manage Ship Confirm Rules
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 28/11/2026
minutes_to_write: 4
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none (document sequences only if the bill of lading / packing slip option is used)
test_records: FSCRT_HF_GF_SCR1, FSCRT_HF_GF_SCR1F
notes: Own test ProcessId 100004743468045; fresh tests 100004744444031 (F). Read back by export compare (existing changed 0) and REST: shipConfirmRules (count 1). Minutes are batch shares (5 tasks run in parallel).
