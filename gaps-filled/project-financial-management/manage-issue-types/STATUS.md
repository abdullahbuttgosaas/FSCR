task_code: PJE_MANAGE_ISSUE_TYPES
task_name: Manage Issue Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJE_PROJECT_ISSUE_TYPE + _TRANSLATION); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (stand-alone record)
test_records: GAPFILL_AB_PF5_IT1 (100004744484637, own test); GAPFILL_AB_PF5_IT2F (100004743527593, fresh F (v1.0.0))
notes: PFM batch 05 (sitting 3). Import: Completed successfully; 1 row processed, 0 failed; IMPORT: PASS. Export compare: 4 -> 5 in both files, added only GAPFILL_AB_PF5_IT1, removed 0, changed 0: RESULT PASS. Fresh tester notes (suggestions only, NOT applied): say the before-count rises with each earlier test; note why the translation compare key is the parent name; a one-line check that NAME is not in the export
