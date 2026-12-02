task_code: ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENTS
task_name: Manage Min-Max Planning Policy Profile Assignments
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-01
minutes_to_write: 8
minutes_to_test: 14
waiting_minutes: 12
fresh_claude_pass: yes (F, R, R2, R3 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS (own classification); ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILES (own profile); an inventory organization and subinventory (ids read by REST)
test_records: FSCRT_HF_GF_MMC1 + FSCRT_HF_GF_MMP1; FSCRT_HF_GF_MMC1F + FSCRT_HF_GF_MMP1F; FSCRT_HF_GF_MMC1R + FSCRT_HF_GF_MMP1F; FSCRT_HF_GF_MMC1 + FSCRT_HF_GF_MMP1F; FSCRT_HF_GF_MMC1F + FSCRT_HF_GF_MMP1R
notes: Own test ProcessId 100004744492041; fresh tests F 100004743534801, R 100004744491776, R2 100004744492253, R3 100004743535484. Read back by export compare (existing changed 0); no REST resource used for this object. Minutes are batch shares (tasks ran in parallel).
