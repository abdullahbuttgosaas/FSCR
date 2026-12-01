task_code: PJF_MANAGE_BURDEN_COST_BASE_TYPES
task_name: Manage Burden Cost Base Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJF_COST_BASE_TYPE/child/lookupCodes
depends_on: none (seeded lookup type PJF_COST_BASE_TYPE, CustomizationLevel E)
test_records: GAPFILL_AB_PF4_BT1 (100004744482406, own test); GAPFILL_AB_PF4_BT2F (100004744483874, fresh F (v1.0.0))
notes: PFM batch 04 (sitting 2). New code in the seeded standard lookup type PJF_COST_BASE_TYPE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 2 -> 3, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): say 'the last line' (not 'the last command') prints the type name; check that the Step 1 code rows match the REST code count; one ready variable line per block; say that the export lists seeded codes (e.g. INDIRECT COST) that are not test codes.
