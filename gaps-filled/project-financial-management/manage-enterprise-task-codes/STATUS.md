task_code: PJT_MANAGE_ENTERPRISE_TASK_CODES
task_name: Manage Enterprise Task Codes
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE + _TRANSLATION, ObjectType PJF_TASKS); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (a free TEXT slot; shares one package and one slot list with PJT_MANAGE_ENTERPRISE_PROJECT_CODES)
test_records: GAPFILL_AB_PF6_ET1 (slot TEXT_ATTR03, disabled) (100004743527546, own test); GAPFILL_AB_PF6_ET2F (100004743527652, fresh F (v1.0.0))
notes: PFM batch 06 (sitting 3). Import: business object Project Task Code, Completed successfully; 1 row processed, 0 failed; IMPORT: PASS. Export compare (new before-export taken after the project-code test): code files 4 -> 5, added only TEXT_ATTR03, LOV files unchanged, removed 0, changed 0: RESULT PASS. Fresh tester notes (suggestions only, NOT applied): reword the 4-codes line as an example; warn that parallel testers can pick the same slot; say how many TEXT slots exist / stop when none is free
