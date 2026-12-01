task_code: PJF_MANAGE_CLASS_CATEGORIES
task_name: Manage Project Class Categories
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_PROJECT_CLASS_CATEGORY + _TRANSLATION, code files header only); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (stand-alone record, every flag N, no project type)
test_records: GAPFILL_AB_PF6_CC1 (100004744484669, own test); GAPFILL_AB_PF6_CC2F (100004743527617, fresh F (v1.0.0))
notes: PFM batch 06 (sitting 3). Import: 3 objects succeeded, 0 failed (read_import_log.py prints a false IMPORT: FAIL from the last 0-rows line). Export compare: categories 2 -> 3, translations 2 -> 3, codes / code translations / set rows unchanged; removed 0, changed 0: RESULT PASS. Fresh tester notes (suggestions only, NOT applied): read_import_log.py could pass on Total Objects Failed 0; say the category count changes over time; builder prints the full local ZIP path
