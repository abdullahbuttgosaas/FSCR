task_code: IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS
task_name: Manage Accepted Credit Card Brands
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 8
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_CBF, first run)
route: FSM CSV task import (IBY_CREDIT_CARD_BRAND, _TRANSLATION)
depends_on: none
test_records: FSCRT_AM_GF_CB1, FSCRT_AM_GF_CBF
notes: Test brands are not accepted (CardIssuerAcceptedFlag N). No REST resource.
