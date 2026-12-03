task_code: ORA_AR_MANAGE_CREDIT_SCORING_MODELS
task_name: Manage Credit Scoring Models
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-12-03
minutes_to_write: 9
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_SMF, first run)
route: FSM CSV task import (model, detail, range)
depends_on: a scorable data point (seeded)
test_records: FSCRT_AM_GF_SM1, FSCRT_AM_GF_SMF
notes: Created disabled; one data point weight 100, one range.
