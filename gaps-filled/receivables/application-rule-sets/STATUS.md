task_code: AR_MANAGE_APPLICATION_RULE_SETS
task_name: Manage Application Rule Sets
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_ARF, first run)
route: FSM CSV task import (AR_APPLICATION_RULE_SET, _RULE, _RULE_DETAIL)
depends_on: none
test_records: FSCRT_AM_GF_AR1, FSCRT_AM_GF_ARF
notes: Copy of the seeded Line And Tax Prorate structure, not frozen. No REST resource.
