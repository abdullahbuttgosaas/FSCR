task_code: AR_MANAGE_AUTOCASH_RULE_SETS
task_name: Manage AutoCash Rule Sets
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_ACF, first run)
route: FSM CSV task import (AR_AUTOCASH_HIERARCHIES, AR_AUTOCASH_RULE_SET)
depends_on: none
test_records: FSCRT_AM_GF_AC1, FSCRT_AM_GF_ACF
notes: No REST resource.
