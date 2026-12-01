task_code: ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS
task_name: Manage Collections Strategy Tasks
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_STF, first run)
route: FSM CSV task import (ORA_IEX_STRATEGY_TASK, _TRANSLATION)
depends_on: none
test_records: FSCRT_AM_GF_ST1, FSCRT_AM_GF_STF
notes: Manual call task; template and program columns empty. No REST resource.
