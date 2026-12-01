task_code: PJT_MANAGE_ENTERPRISE_PROJECT_CODES
task_name: Manage Enterprise Project Codes
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE + _TRANSLATION, ObjectType PJF_STRUCTURES); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (a free TEXT slot; shares one package and one slot list with PJT_MANAGE_ENTERPRISE_TASK_CODES)
test_records: GAPFILL_AB_PF6_EP1 (slot TEXT_ATTR02, disabled) (100004743527423, own test); GAPFILL_AB_PF6_EP2F (100004744486420, fresh F (v1.0.0))
notes: PFM batch 06 (sitting 3). Import: business object Project Code, Completed successfully; 1 row processed, 0 failed; IMPORT: PASS. Export compare (second export, the first gave no ZIP): code files 3 -> 4, added only TEXT_ATTR02, LOV files unchanged, removed 0, changed 0: RESULT PASS. Fresh tester notes (suggestions only, NOT applied): say counts grow, trust the slot script; TEXT_ATTR04 now proven (GUESS could become VERIFIED); one-line check NAME not a ColumnHeaderText; add Language to the translation compare key
