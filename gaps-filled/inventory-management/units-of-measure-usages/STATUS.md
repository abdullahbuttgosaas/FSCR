task_code: ORA_INV_MANAGE_UNITS_OF_MEASURE_USAGES
task_name: Manage Units of Measure Usages
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 8
minutes_to_test: 12
waiting_minutes: 9
fresh_claude_pass: yes (F, R, R2 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: a test item of my own created by REST itemsV2 (master + organization); an inventory organization (referenced)
test_records: usage of test item FSCRT_HF_GF_ITM1; item FSCRT_HF_GF_UU1F + usage; item FSCRT_HF_GF_UU1R + usage; item FSCRT_HF_GF_UU1R2 + usage; test item FSCRT_HF_GF_ITM1 (REST itemsV2, master + organization)
notes: Own test ProcessId 100004744542244; fresh tests F 100004743574289, R 100004743575475, R2 100004744543036. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
