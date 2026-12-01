task_code: AR_MANAGE_REVENUE_CONTINGENCIES
task_name: Manage Revenue Contingencies
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 8
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_RCF, first run)
route: FSM CSV task import (AR_REVENUE_CONTINGENCY.csv)
depends_on: none
test_records: FSCRT_AM_GF_RC1, FSCRT_AM_GF_RCF
notes: No REST resource for revenue contingencies; the after-export is the read-back.
