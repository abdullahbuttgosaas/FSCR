task_code: AR_MANAGE_RECEIVABLES_DISTRIBUTION_SETS
task_name: Manage Receivables Distribution Sets
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-12-03
minutes_to_write: 14
minutes_to_test: 3
waiting_minutes: 8
fresh_claude_pass: yes (FSCRT_AM_GF_DSR after a fix; FSCRT_AM_GF_DSF stopped before import)
route: FSM CSV task import (AR_DISTRIBUTION_SET, _LINE)
depends_on: BU and ledger from the activities export; revenue account read live by REST
test_records: FSCRT_AM_GF_DS1, FSCRT_AM_GF_DSF, FSCRT_AM_GF_DSR
notes: Created inactive (Status I) with one 100% revenue line.
