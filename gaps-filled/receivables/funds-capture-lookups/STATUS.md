task_code: IBY_MANAGE_LOOKUPS:_FUNDS_CAPTURE
task_name: Manage Funds Capture Lookups
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_FLF, first run)
route: FSM CSV task import (FUN_APP_GENERIC_LOOKUP, _TRANSLATION)
depends_on: an existing funds capture lookup type
test_records: FSCRT_AM_GF_FL2, FSCRT_AM_GF_FLF
notes: Adds a code to an existing lookup type (IBY_BANK_CHARGE_BEARER in the tests). First try FSCRT_AM_GF_FL1 refused (ChangeSinceLastRefresh required), nothing created.
