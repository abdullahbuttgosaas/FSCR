task_code: PJE_MANAGE_DELIVERABLE_TYPES
task_name: Manage Deliverable Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJT_PROJECT_DELIVERABLE_TYPE + _TRANSLATION); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (stand-alone record)
test_records: GAPFILL_AB_PF5_DT1 (100004744482910, own test); GAPFILL_AB_PF5_DT2F (100004743527643, fresh F (v1.0.0))
notes: PFM batch 05 (sitting 3). Import: Completed successfully; 1 row processed, 0 failed; IMPORT: PASS. Export compare: 11 -> 12 in both files, added only GAPFILL_AB_PF5_DT1 (class DOCUMENT, EnterpriseId filled as 1), removed 0, changed 0: RESULT PASS. Fresh tester notes (suggestions only, NOT applied): say the before-count is higher after earlier runs; list the Total Objects lines; a quick check that NAME is not in the export
