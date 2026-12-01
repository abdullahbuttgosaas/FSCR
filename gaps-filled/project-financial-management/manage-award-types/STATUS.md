task_code: ORA_GMS_MANAGE_AWARD_TYPES
task_name: Manage Award Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/ORA_GMS_AWARD_TYPE/child/lookupCodes
depends_on: none (seeded lookup type ORA_GMS_AWARD_TYPE, CustomizationLevel E)
test_records: GAPFILL_AB_PF4_AT1 (100004744483669, own test); GAPFILL_AB_PF4_AT2F (100004744485423, fresh F (v1.0.0))
notes: PFM batch 04 (sitting 2). New code in the seeded standard lookup type ORA_GMS_AWARD_TYPE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 0 -> 1, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): ready variable header in every block (FSCR, GAPS, RUN, CODE, MEANING, DESC, PREFIX); create RUN first (mkdir -p); put the code-count print in the Step 2 block; say the row-count block runs in the Step 1 call.
