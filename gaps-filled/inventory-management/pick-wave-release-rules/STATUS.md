task_code: WSH_MANAGE_PICK_WAVE_RELEASE_RULES
task_name: Manage Pick Wave Release Rules
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 7
minutes_to_test: 12
waiting_minutes: 10
fresh_claude_pass: yes (F, R, R2 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: WSH_MANAGE_RELEASE_SEQUENCE_RULES; INV_MANAGE_PICK_SLIP_GROUPING_RULES; WSH_MANAGE_SHIP_CONFIRM_RULES (optional); an inventory organization with a staging subinventory (all only referenced)
test_records: FSCRT_HF_GF_PWR1; FSCRT_HF_GF_PWR1F; FSCRT_HF_GF_PWR1R; FSCRT_HF_GF_PWR1R2
notes: Own test ProcessId 100004743535106; fresh tests F 100004743535144, R 100004743535195, R2 100004743535281. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
