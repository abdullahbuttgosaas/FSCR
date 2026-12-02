task_code: ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILES
task_name: Manage Min-Max Planning Policy Profiles
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none
test_records: FSCRT_HF_GF_MMP1, FSCRT_HF_GF_MMP1F; MMP1R (prerequisite, sitting 4); MMP1R2
notes: Own test ProcessId 100004743514361; fresh tests 100004743516320 (F). Read back by export compare (existing changed 0) and REST: none (no REST resource found). Minutes are batch shares (tasks run in parallel). Sitting 4: compare fixed for export noise, fresh test R2 100004743535426: PASS.
