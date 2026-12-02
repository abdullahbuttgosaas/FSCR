task_code: DOO_MANAGE_TASK_STATUS_CONDITIONS
task_name: Manage Task Status Conditions
module: Order Management
status: tested
filled_by: AK
date: 2026-12-01
minutes_to_write: 6
minutes_to_test: 9
waiting_minutes: 8
fresh_claude_pass: yes (F pass; wording fixed; R pass)
route: FSM CSV (task-level export/import; prerequisite status list through DOO_MANAGE_STATUS_VALUES)
depends_on: DOO_MANAGE_TASK_TYPES (own task type); DOO_MANAGE_STATUS_VALUES (own status code and the task type's status list in ORA_DOO_PROCESS_TASK_STATUS)
test_records: status list + conditions on FSCRT_AK_GF_TT1 (ST1), FSCRT_AK_GF_TTF (STF), FSCRT_AK_GF_TTR (STR)
notes: Try 1 refused (JBO-25072 LOV_SourceTaskStatusCode: the task type had no status list); cause proven by loading the status list and re-importing the same package unchanged (try 2 passed). Fresh test F and re-test R after wording fixes passed; 0 existing changed. retest_after_wording_fix: done
