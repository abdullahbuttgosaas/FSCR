task_code: AR_MANAGE_AUTOMATCH_RULE_SETS
task_name: Manage AutoMatch Rule Sets
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_MRF, first run)
route: FSM CSV task import (AR_AUTOMATCH_RULES)
depends_on: none
test_records: FSCRT_AM_GF_MR1, FSCRT_AM_GF_MRF
notes: Test records are inactive (ActiveFlag N). No REST resource.
