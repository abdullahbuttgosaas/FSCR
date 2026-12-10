task_code: PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS
task_name: Manage Project Foundation Descriptive Flexfields
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, no wrong sentence)
route: FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py; read-back by second export
depends_on: a character value set (Text 150, read live) and a free ATTRIBUTE column
test_records: GAPFILL_AB_PF18_CTX2 (ProcessId 100004744543006); GAPFILL_AB_PF18_CTX2F (100004744543171, fresh F)
notes: Batch 18. Passed first try. The export of this task also lists the project flexfield contexts, so a context added by the sister task shows up as an extra added row between the before and after export (expected). Fresh test: Tester started the read-back export in parallel with the import by mistake; it still passed. Suggestion not applied: say Step 5 starts only after the import returned.
