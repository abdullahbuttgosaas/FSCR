task_code: AR_MANAGE_LATE_CHARGE_SCHEDULES
task_name: Manage Late Charge Schedules
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-12-03
minutes_to_write: 10
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_LCF, first run)
route: FSM CSV task import (AR_CHARGE_SCHEDULES, _HEADER, _LINE)
depends_on: an interest tier (test tier FSCRT_AM_GF_IT1)
test_records: FSCRT_AM_GF_LC1, FSCRT_AM_GF_LCF
notes: Percentage rates per tier line; unused until a profile class names the schedule.
