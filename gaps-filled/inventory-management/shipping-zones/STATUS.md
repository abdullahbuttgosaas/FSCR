task_code: WSH_MANAGE_SHIPPING_ZONES
task_name: Manage Shipping Zones
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 9
minutes_to_test: 11
waiting_minutes: 11
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none (the package creates its own zone type)
test_records: zone type FSCRT_HF_GF_ZT1 and zone FSCRT_HF_GF_ZN1; zone FSCRT_HF_GF_ZN1F with type FSCRT_HF_GF_ZN1F_T; zone FSCRT_HF_GF_ZN1R with type FSCRT_HF_GF_ZN1R_T
notes: Own test ProcessId 100004744493024; fresh tests F 100004744494040, R 100004744493236. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
