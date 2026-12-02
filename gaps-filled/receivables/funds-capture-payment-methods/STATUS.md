task_code: IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS
task_name: Manage Funds Capture Payment Methods
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 8
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_PMF, first run)
route: FSM CSV task import (IBY_FC_PAYMENT_METHOD, ORA_IBY_FC_PAYMENT_METH_ATTR, _TRANSLATION)
depends_on: none
test_records: FSCRT_AM_GF_PM1, FSCRT_AM_GF_PMF
notes: Copy of the seeded CASH method's attributes. No REST resource.
