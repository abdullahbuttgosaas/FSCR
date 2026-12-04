task_code: ORA_INV_MANAGE_INVENTORY_CONSUMPTION_RULES
task_name: Manage Consumption Rules
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 7
minutes_to_test: 12
waiting_minutes: 9
fresh_claude_pass: yes (F, R, R2 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: a test item of my own (REST itemsV2); two subinventories (referenced)
test_records: rule for test item FSCRT_HF_GF_ITM1 (Subinventory Transfer); item FSCRT_HF_GF_CR1F + rule; item FSCRT_HF_GF_CR1R + rule; item FSCRT_HF_GF_CR1R2 + rule
notes: Own test ProcessId 100004743574206; fresh tests F 100004743574298, R 100004744542519, R2 100004744543045. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
