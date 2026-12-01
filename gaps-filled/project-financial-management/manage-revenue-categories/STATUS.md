task_code: PJF_MANAGE_REVENUE_CATEGORIES
task_name: Manage Revenue Categories
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJF_REVENUE_CATEGORY/child/lookupCodes
depends_on: none (seeded lookup type PJF_REVENUE_CATEGORY, CustomizationLevel E)
test_records: GAPFILL_AB_PF4_RV1 (100004743527224, own test); GAPFILL_AB_PF4_RV2F (100004744484568, fresh F (v1.0.0))
notes: PFM batch 04 (sitting 2). New code in the seeded standard lookup type PJF_REVENUE_CATEGORY (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 8 -> 9, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): say 'the scope_lookup_types.py line prints the type' (the ZIP line comes first); code-count command inside the Step 2 block; create RUN first (mkdir -p); keep MEANING quoted as a shell variable.
