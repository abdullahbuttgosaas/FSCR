task_code: INV_MANAGE_PICKING_RULE_ASSIGNMENTS
task_name: Manage Picking Rule Assignments
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 8
minutes_to_test: 9
waiting_minutes: 9
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: INV_MANAGE_PICKING_RULES (own rule, copied unchanged as parent); an inventory organization (referenced)
test_records: assignment of FSCRT_HF_GF_PR1 (seq 901, disabled); assignment of FSCRT_HF_GF_PR1F (seq 902, disabled); assignment of FSCRT_HF_GF_PR1R (seq 903, disabled)
notes: Own test ProcessId 100004743533439; fresh tests F 100004743533522, R 100004744491754. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
