task_code: AR_MANAGE_AUTOINVOICE_LINE_ORDERING_RULES
task_name: Manage AutoInvoice Line Ordering Rules
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (retest FSCRT_AM_GF_LOR after two wording fixes; first run FSCRT_AM_GF_LOF passed)
route: FSM CSV task import (AR_AI_LINE_ORDERING_RULE, ORA_AR_AI_LINE_ORDER_BY)
depends_on: none
test_records: FSCRT_AM_GF_LO1, FSCRT_AM_GF_LOF, FSCRT_AM_GF_LOR
notes: No REST resource; the after-export is the read-back.
