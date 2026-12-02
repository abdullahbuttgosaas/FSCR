task_code: ORA_INV_POLICY_PROFILE_ASSIGNMENTS
task_name: Policy Profile Assignments
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 14
waiting_minutes: 12
fresh_claude_pass: yes (F, R, R2 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS (own classification); ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILES (own profile); an inventory organization and subinventory (ids read by REST)
test_records: FSCRT_HF_GF_MMC1R + FSCRT_HF_GF_MMP1; FSCRT_HF_GF_MMC1F + FSCRT_HF_GF_MMP1; FSCRT_HF_GF_MMC1R + FSCRT_HF_GF_MMP1R (prerequisite profile FSCRT_HF_GF_MMP1R created by the tester, ProcessId 100004744492281); FSCRT_HF_GF_MMC1 + FSCRT_HF_GF_MMP1R2; FSCRT_HF_GF_MMP1R (prerequisite profile)
notes: Own test ProcessId 100004743535116; fresh tests F 100004743533728, R 100004744492301, R2 100004743533876. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
