task_code: ORA_MANAGE_REGULATORY_AUTHORITY_FOR_PRODUCT_RECALL
task_name: Manage Regulatory Authority for Product Recall
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 28/11/2026
minutes_to_write: 7
minutes_to_test: 12
waiting_minutes: 11
fresh_claude_pass: yes (F and R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: an active business unit (existing, only referenced)
test_records: FSCRT_HF_GF_RA1, FSCRT_HF_GF_RA1F, FSCRT_HF_GF_RA1R
notes: Own test ProcessId 100004743467217; fresh tests 100004744443346 (F), 100004744442540 (R). Read back by export compare (existing changed 0) and REST: recallRegulatoryAuthorities (count 1). Minutes are batch shares (5 tasks run in parallel).
