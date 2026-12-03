task_code: IBY_MANAGE_FLEXFIELDS:_EXTERNAL_CONNECTIVITY
task_name: Manage Payment System Connectivity Flexfields
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F passed on path A with EnabledFlag N, after the deployment wording fix; no wrong sentence)
route: FSM setup CSV import, ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv with the flexfield parent row unchanged (from the export, or from REST descriptiveFlexfields when absent)
depends_on: an IBY descriptive flexfield (e.g. IBY_BEPINFO, read live by REST descriptiveFlexfields)
test_records: FSCRT_AK_GF_CTX3; FSCRT_AK_GF_CTX3F
notes: own test on path B (parent row from REST via dff_parent_from_rest.py; parent and Context Data Element rows seeded 2021, unchanged); shares the export scope with Manage Disbursement Flexfields; import deploys the flexfield; CTX3 enabled (Y), CTX3F disabled (N)
