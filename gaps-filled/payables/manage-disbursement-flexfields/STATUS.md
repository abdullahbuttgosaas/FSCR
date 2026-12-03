task_code: IBY_MANAGE_FLEXFIELDS:_DISBURSEMENTS
task_name: Manage Disbursement Flexfields
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 7
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F passed on path A; deployment sentence was wrong, fixed; retest R passed with EnabledFlag N, no wrong sentence)
route: FSM setup CSV import, ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv with the flexfield parent row unchanged (from the export, or from REST descriptiveFlexfields when absent)
depends_on: an IBY descriptive flexfield (e.g. IBY_PAYMENT_METHODS, read live by REST descriptiveFlexfields)
test_records: FSCRT_AK_GF_CTX2; FSCRT_AK_GF_CTX2F; FSCRT_AK_GF_CTX2R
notes: own test on path B (parent row from REST values; parent and Context Data Element rows seeded 2021, unchanged); shares the export scope with Manage Payment System Connectivity Flexfields; import deploys the flexfield; CTX2 and CTX2F enabled (Y), CTX2R disabled (N)
