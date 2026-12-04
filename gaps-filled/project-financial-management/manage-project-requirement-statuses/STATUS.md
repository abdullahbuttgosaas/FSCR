task_code: ORA_PJT_MANAGE_REQUIREMENT_STATUSES
task_name: Manage Project Requirement Statuses
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 3
minutes_to_test: 5
waiting_minutes: 6
fresh_claude_pass: yes (F PASS on v1.0.0, 100004743577161; wording fixed to v1.0.1; R PASS 100004743578291)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJT_REQMT_STATUS/child/lookupCodes
depends_on: none (seeded lookup type PJT_REQMT_STATUS, CustomizationLevel E)
test_records: GAPFILL_AB_PF23_RS1 (100004744550036, own test); GAPFILL_AB_PF23_RS2F (100004743577161, fresh F); GAPFILL_AB_PF23_RS3R (100004743578291, R)
notes: Lookup type found in the export metadata (PJT_REQMT_STATUS), not guessable from the task name. REST codes 4 -> 5, type unchanged, export compare PASS. F tester notes fixed in v1.0.1 (third command, 2 CSV files, counts grow). R found no wrong sentence. Suggestions NOT applied: say what "third command" counts; add a third row-count case; state the expected before count.
