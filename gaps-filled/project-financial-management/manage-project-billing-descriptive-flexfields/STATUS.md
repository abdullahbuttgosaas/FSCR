task_code: PJB_MANAGE_PROJECT_BILLING_DESCRIPTIVE_FLEXFIELDS
task_name: Manage Project Billing Descriptive Flexfields
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-10
minutes_to_write: 2
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent row copied unchanged + ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT + ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT; other 10 files header only), new disabled context with one Text 150 segment (dff_context_package.py); read-back by second export
depends_on: none (the flexfield PJB_INVOICE_HEADERS_FLEX must already have a row in the task export; seeded value set Text 150)
test_records: FSCRT_AA_GF_DBL1 + segment FSCRT_AA_GF_SBL1 (100004744593188, own test); FSCRT_AA_GF_DBL2F + segment FSCRT_AA_GF_SBL2F (100004744594700, fresh F (v1.0.0))
notes: PFM batch 23 (sitting 12, AA). Own test IMPORT PASS (3 rows: flexfield row unchanged + context + segment); second export: only the new context and segment added, removed 0, changed 0 (RESULT PASS); flexfield PJB_INVOICE_HEADERS_FLEX, context disabled (EnabledFlag N), segment on ATTRIBUTE15, value set Text 150; flexfield row changed 0. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
