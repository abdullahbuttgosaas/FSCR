task_code: ORA_PJT_MANAGE_TASK_DESCR_FLEX
task_name: Manage Project Task Descriptive Flexfields
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-10
minutes_to_write: 2
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent row copied unchanged + ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT + ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT; other 10 files header only), new disabled context with one Text 150 segment (dff_context_package.py); read-back by second export
depends_on: none (the flexfield PJF_TASK_STRUCTURE_DFF must already have a row in the task export; seeded value set Text 150)
test_records: FSCRT_AA_GF_DTK1 + segment FSCRT_AA_GF_STK1 (100004743628433, own test); FSCRT_AA_GF_DTK2F + segment FSCRT_AA_GF_STK2F (100004744592155, fresh F (v1.0.0))
notes: PFM batch 24 (sitting 12, AA). Own test IMPORT PASS (3 rows: flexfield row unchanged + context + segment); second export: only the new context and segment added, removed 0, changed 0 (RESULT PASS); flexfield PJF_TASK_STRUCTURE_DFF, context disabled (EnabledFlag N), segment on ATTRIBUTE5, value set Text 150; flexfield row changed 0. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
