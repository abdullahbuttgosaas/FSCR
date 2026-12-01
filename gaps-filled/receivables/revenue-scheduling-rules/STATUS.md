task_code: AR_MANAGE_REVENUE_SCHEDULING_RULES
task_name: Manage Revenue Scheduling Rules
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_RSF, first run)
route: FSM CSV task import (AR_ACCOUNTING_RULE, AR_ACCOUNTING_RULE_SCHEDULE)
depends_on: none
test_records: FSCRT_AM_GF_RS1, FSCRT_AM_GF_RSF
notes: ModuleId, CalendarId and Frequency left empty (internal values); REST has only a read-only LOV.
