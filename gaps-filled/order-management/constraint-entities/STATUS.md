task_code: DOO_MANAGE_CONSTRAINT_OBJECTS
task_name: Manage Constraint Entities
module: Order Management
status: tested
filled_by: AK
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: yes (F pass, no wording change needed)
route: FSM CSV (task-level export/import)
depends_on: none (refers to an existing orchestration process, task and service; seeded bill-only ones used)
test_records: FSCRT_AK_GF_CE1, FSCRT_AK_GF_CEF
notes: Own test and fresh test F passed first time; read back by after-export compare (0 existing changed). retest_after_wording_fix: not needed (no wording change)
