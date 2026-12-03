task_code: AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS
task_name: Manage Payables Descriptive Flexfields
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 7
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F passed; deployment sentence was wrong (the import deploys the flexfield), fixed; retest R passed with EnabledFlag N, no wrong sentence)
route: FSM setup CSV import, ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv with the flexfield row copied unchanged; no REST resource
depends_on: a Payables flexfield already present in the export (e.g. AP_INVOICES)
test_records: FSCRT_AK_GF_CTX1; FSCRT_AK_GF_CTX1F; FSCRT_AK_GF_CTX1R
notes: new context on AP_INVOICES with the flexfield row copied unchanged (compare: changed 0); the FSM import deploys the flexfield automatically; CTX1 and CTX1F were loaded enabled (Y) before this was known, CTX1R disabled (N)
