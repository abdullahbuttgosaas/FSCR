task_code: WSH_MANAGE_SHIPPING_EXCEPTIONS
task_name: Manage Shipping Exceptions
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 28/11/2026
minutes_to_write: 4
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed in batch 03; R passed in batch 05 after a template wording fix; R reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none
test_records: FSCRT_HF_GF_EXC1, FSCRT_HF_GF_EXC1F, FSCRT_HF_GF_EXC1R
notes: Own test ProcessId 100004744442387; fresh tests 100004744442477 (F), 100004743520335 (R, 01/12/2026). Read back by export compare (existing changed 0) and REST: none for definitions (shippingExceptions holds logged exceptions). Minutes are batch shares (5 tasks run in parallel).
