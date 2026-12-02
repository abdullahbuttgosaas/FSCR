task_code: AR_MANAGE_STANDARD_MEMO_LINES
task_name: Manage Standard Memo Lines
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_MLF, first run)
route: FSM CSV task import (AR_MEMO_LINE, AR_MEMO_LINE_TRANSLATION); REST memoLinesLOV read-back
depends_on: none
test_records: FSCRT_AM_GF_ML1, FSCRT_AM_GF_MLF
notes: Read back by export and by REST memoLinesLOV (read-only LOV).
