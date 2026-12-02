task_code: INV_MANAGE_ACCOUNT_ALIASES
task_name: Manage Account Aliases
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 10
minutes_to_test: 9
waiting_minutes: 9
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD (an existing value of its value set, only referenced); an inventory organization with a valid account (referenced)
test_records: alias A in an existing test organization, Description FSCRT_HF_GF_AA1; alias C, Description FSCRT_HF_GF_AA1F; alias B, Description FSCRT_HF_GF_AA1R
notes: Own test ProcessId 100004743533974; fresh tests F 100004744492398, R 100004743535913. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
