task_code: DOO_MANAGE_JEOPARDY_THRESHOLDS
task_name: Manage Jeopardy Thresholds
module: Order Management
status: tested
filled_by: AK
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (F pass, no wording change needed)
route: FSM CSV (task-level export/import)
depends_on: DOO_MANAGE_TASK_TYPES (own task type); optional DOO_MANAGE_JEOPARDY_PRIORITIES
test_records: FSCRT_AK_GF_JT1 (on task type FSCRT_AK_GF_TT1), FSCRT_AK_GF_JTF (on FSCRT_AK_GF_TTF)
notes: Own test and fresh test F passed first time; read back by after-export compare (0 existing changed). retest_after_wording_fix: not needed (no wording change)
