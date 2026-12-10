task_code: ORA_PJT_MANAGE_PROJECT_DESCR_FLEX
task_name: Manage Project Descriptive Flexfields
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, wording fixed, fresh R PASS)
route: FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py; read-back by second export
depends_on: a character value set (Text 150, read live) and a free ATTRIBUTE column
test_records: GAPFILL_AB_PF18_CTX1 (ProcessId 100004743575505); GAPFILL_AB_PF18_CTX1F (100004744543095, fresh F); GAPFILL_AB_PF18_CTX1R (100004743574853, fresh R)
notes: Batch 18. Passed first try. A context uses a column only inside itself; the helper refuses a column used by a global segment. Fresh test: F: file names and a grep example added; R passed. Suggestions not applied: echo labels on the grep; run Step 5 only after the import returned.
