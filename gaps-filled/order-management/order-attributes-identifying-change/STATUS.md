task_code: DOO_MANAGE_ORDER_ATTRIBUTES_IDENTIFYING_CHANGE
task_name: Manage Order Attributes That Identify Change
module: Order Management
status: tested
filled_by: AK
date: 2026-12-01
minutes_to_write: 8
minutes_to_test: 7
waiting_minutes: 6
fresh_claude_pass: yes (F pass with 2 unclear sentences; fixed; R pass, no wrong sentence)
route: FSM CSV
depends_on: a task type of your own (Manage Task Types)
test_records: change attribute DOO_ORDER_HEADERS_V / PartialShipAllowedFlag on task types FSCRT_AK_GF_TT1, _TTF, _TTR
notes: Own test, fresh test F and re-test R passed; read back by after-export compare (0 existing changed). retest_after_wording_fix: done (R passed)
