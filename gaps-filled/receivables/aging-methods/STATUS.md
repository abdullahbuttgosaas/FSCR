task_code: IEX_MANAGE_AGING_METHODS
task_name: Manage Aging Methods
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_AMF, first run)
route: FSM CSV task import (IEX_AGING_BUCKET, _LINE, _LINE_TRANSLATION)
depends_on: none
test_records: FSCRT_AM_GF_AM1, FSCRT_AM_GF_AMF
notes: Same package as Manage Interest Tiers (AgingType tells them apart); fresh tests of the two ran one after the other. No REST resource.
