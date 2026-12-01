task_code: PJF_MANAGE_BURDEN_COST_CODES
task_name: Manage Burden Cost Codes
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 3
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJF_IND_COST_CODE); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (stand-alone record, ReportDirectFlag N)
test_records: GAPFILL_AB_PF6_BC1 (100004744485833, own test); GAPFILL_AB_PF6_BC2F (100004744487374, fresh F (v1.0.0))
notes: PFM batch 06 (sitting 3). Import: Completed successfully; 1 row processed, 0 failed; IMPORT: PASS. Export compare: 1 -> 2, added only GAPFILL_AB_PF6_BC1, removed 0, changed 0: RESULT PASS. Fresh tester notes (suggestions only, NOT applied): say the before-count depends on earlier runs; say the count command lists CSV files only (one line); one-line check that NAME is not in the export
