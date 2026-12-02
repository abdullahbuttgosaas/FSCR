task_code: ORA_IEX_MANAGE_COLLECTIONS_SCORING_DATA_POINTS
task_name: Manage Collections Scoring Data Points
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_DPF, first run)
route: FSM CSV task import (ORA_IEX_SCORE_COMP_TYPE, _TRANSLATION)
depends_on: none
test_records: FSCRT_AM_GF_DP1, FSCRT_AM_GF_DPF
notes: SQL copied from a seeded data point. No REST resource.
