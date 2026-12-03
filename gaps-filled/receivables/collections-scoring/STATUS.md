task_code: ORA_IEX_MANAGE_COLLECTIONS_SCORING
task_name: Manage Collections Scoring
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-12-03
minutes_to_write: 12
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_CSF, first run)
route: FSM CSV task import (ORA_IEX_SCORE and 5 child CSVs), copy of an existing score
depends_on: an existing score to copy (seeded)
test_records: FSCRT_AM_GF_CS1, FSCRT_AM_GF_CSF
notes: Created disabled (EnabledFlag N) by copying a seeded score. No REST resource used.
