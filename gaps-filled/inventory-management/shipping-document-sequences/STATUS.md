task_code: WSH_MANAGE_SHIPPING_DOCUMENT_SEQUENCE
task_name: Manage Shipping Document Sequences
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 7
minutes_to_test: 10
waiting_minutes: 9
fresh_claude_pass: yes (F, R, R2 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: Shipping ModuleId read by REST (lookup ORA_WSH_ASN_STATUS); no assignment
test_records: FSCRT_HF_GF_SDS1; FSCRT_HF_GF_SDS1F; FSCRT_HF_GF_SDS1R; FSCRT_HF_GF_SDS1R2
notes: Own test ProcessId 100004744491854; fresh tests F 100004744492385, R 100004743536728, R2 100004744492448. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
