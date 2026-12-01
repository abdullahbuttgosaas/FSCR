task_code: PJF_MANAGE_SERVICE_TYPES
task_name: Manage Service Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJF_SERVICE_TYPE/child/lookupCodes
depends_on: none (seeded lookup type PJF_SERVICE_TYPE, CustomizationLevel E)
test_records: GAPFILL_AB_PF4_ST1 (100004743527185, own test); GAPFILL_AB_PF4_ST2F (100004744482578, fresh F (v1.0.0))
notes: PFM batch 04 (sitting 2). New code in the seeded standard lookup type PJF_SERVICE_TYPE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 0 -> 1, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): move the code-count print into the Step 2 block; shell variables at the top of each block (paths with spaces); the builder prints the full local ZIP path (harmless); a check that RUN is empty.
