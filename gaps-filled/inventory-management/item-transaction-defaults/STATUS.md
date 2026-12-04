task_code: INV_MANAGE_ITEM_TRANSACTION_DEFAULTS
task_name: Manage Item Transaction Defaults
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 9
minutes_to_test: 12
waiting_minutes: 11
fresh_claude_pass: yes (F, R, R2 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: a transaction-enabled test item of my own (REST itemsV2); an active storage subinventory (referenced)
test_records: default of test item FSCRT_HF_GF_ITM2 (storage subinventory, type 2); item FSCRT_HF_GF_ITD1F + default; item FSCRT_HF_GF_ITD1R + default; item FSCRT_HF_GF_ITD1R2 + default; test item FSCRT_HF_GF_ITM2 (transaction-enabled, REST itemsV2)
notes: Own test ProcessId 100004743574233; fresh tests F 100004743571926, R 100004743571980, R2 100004743575560. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
