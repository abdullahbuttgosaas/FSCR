task_code: ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES
task_name: Manage Collections Strategies
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 8
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_SGF, first run)
route: FSM CSV task import (strategy group as unchanged parent + template, translation, work template)
depends_on: ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS (a strategy task), an existing strategy group
test_records: FSCRT_AM_GF_SG1, FSCRT_AM_GF_SGF
notes: Seeded group sent unchanged as parent (changed 0). Strategies disabled. No REST resource.
