task_code: GL_CREATE_REVALUATION_DEFINITION
task_name: Manage Revaluations
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 25
minutes_to_test: 10
waiting_minutes: 20
fresh_claude_pass: yes (RE5F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: chart of accounts, existing accounts, a conversion rate type
test_records: RE1 (4502926 refused), RE2 (4502932 refused), RE3 (4507180 refused), FSCRT_SS_GF_RE4 (4507194), FSCRT_SS_GF_RE5F (4507218)
notes: Definitions only, never submitted; codes found from import errors (no lookup or REST resource). Minutes approximate, include sitting 1 tries.
