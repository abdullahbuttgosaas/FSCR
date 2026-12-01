task_code: PJS_MANAGE_KPI_CATEGORIES
task_name: Manage KPI Categories
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJS_PERF_KEY_AREAS/child/lookupCodes
depends_on: none (seeded lookup type PJS_PERF_KEY_AREAS, CustomizationLevel U)
test_records: GAPFILL_AB_PF5_KC1 (100004743528040, own test); GAPFILL_AB_PF5_KC2F (100004743527631, fresh F (v1.0.0))
notes: PFM batch 05 (sitting 3). Import: Completed successfully; 2 rows processed (type row unchanged + code), 0 failed; IMPORT: PASS. REST read-back: codes 5 -> 6, added 1, removed 0, changed 0; type row unchanged: READBACK PASS. Export compare: RESULT PASS (first import ever: the export now lists the type and all codes). Fresh tester notes (suggestions only, NOT applied): Prerequisites could say the count is higher after earlier runs; echo build rc; say re-run compare shows exactly added 1; list the extra log lines (Total Objects ...)
