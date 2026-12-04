task_code: ORA_MANAGE_ITEM_SPECIFIC_UOM_CONVERSIONS
task_name: Manage Item-Specific UOM Conversions
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 7
minutes_to_test: 12
waiting_minutes: 9
fresh_claude_pass: yes (F, R, R2 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: a test item of my own created by REST itemsV2; an existing interclass row for the item's primary UOM (pattern)
test_records: interclass conversion of test item FSCRT_HF_GF_ITM1 (EA to Doz); item FSCRT_HF_GF_UC1F + conversion; item FSCRT_HF_GF_UC1R + conversion; item FSCRT_HF_GF_UC1R2 + conversion
notes: Own test ProcessId 100004743575338; fresh tests F 100004743575449, R 100004743573472, R2 100004744542662. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
