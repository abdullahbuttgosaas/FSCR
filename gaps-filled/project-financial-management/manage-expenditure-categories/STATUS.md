task_code: PJF_MANAGE_EXPENDITURE_CATEGORIES
task_name: Manage Expenditure Categories
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_EXPEND_CATEGORY + PJF_EXPEND_CATEGORY_TRANSLATION); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (stand-alone record)
test_records: GAPFILL_AB_PF4_EC1 (100004743527248, own test); GAPFILL_AB_PF4_EC2F (100004744485437, fresh F (v1.0.0))
notes: PFM batch 04 (sitting 2). New stand-alone record in PJF_EXPEND_CATEGORY + PJF_EXPEND_CATEGORY_TRANSLATION. Own test PASS on try 1 (start date sent): 1 row processed, 0 failed; export compare 4 -> 5 rows, added only the new record, removed 0, changed 0: RESULT PASS. No REST resource found. Fresh tester notes (suggestions only, NOT applied): the row-count command lists only the CSVs (the XML needs ls); say 'some categories already exist' instead of the count; give a command to check NAME is not in the export; set shell variables at the top of each block.
