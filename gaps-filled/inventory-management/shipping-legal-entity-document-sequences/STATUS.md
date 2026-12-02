task_code: ORA_WSH_MANAGE_SHIPPING_LEGAL_ENTITY_DOCUMENT_SEQUENCES
task_name: Manage Shipping Legal Entity Document Sequences
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 9
waiting_minutes: 9
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: Shipping ModuleId read by REST (lookup ORA_WSH_ASN_STATUS); no assignment
test_records: FSCRT_HF_GF_LDS1; FSCRT_HF_GF_LDS1F; FSCRT_HF_GF_LDS1R
notes: Own test ProcessId 100004743536477; fresh tests F 100004743536588, R 100004743535897. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
