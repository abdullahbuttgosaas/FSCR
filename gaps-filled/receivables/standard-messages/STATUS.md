task_code: AR_MANAGE_STANDARD_MESSAGES
task_name: Manage Standard Messages
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-12-03
minutes_to_write: 8
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_MSF, first run)
route: FSM CSV task import (AR_STANDARD_MESSAGE, _TRANSLATION)
depends_on: none
test_records: FSCRT_AM_GF_MS1, FSCRT_AM_GF_MSF
notes: Statement message (HOLIDAY, STATEMENTS); printed only when a statement run names it. No REST resource.
