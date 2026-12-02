task_code: ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS
task_name: Manage Min-Max Planning Classification Groups
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 7
minutes_to_test: 10
waiting_minutes: 8
fresh_claude_pass: yes (F and R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: the seeded Default classification group (copied unchanged); an item category (referenced)
test_records: FSCRT_HF_GF_MMC1, FSCRT_HF_GF_MMC1F, FSCRT_HF_GF_MMC1R; MMC1R2
notes: Own test ProcessId 100004743518951; fresh tests 100004744477555 (F), 100004744480396 (R). Read back by export compare (existing changed 0) and REST: none (export compare only). Minutes are batch shares (tasks run in parallel). Sitting 4: compare fixed for export noise, fresh test R2 100004743533806: PASS.
