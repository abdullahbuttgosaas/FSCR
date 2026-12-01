task_code: PJS_MANAGE_TREND_INDICATORS
task_name: Manage Trend Indicators
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJS_PERF_TREND_INDICATORS/child/lookupCodes
depends_on: none (seeded lookup type PJS_PERF_TREND_INDICATORS, CustomizationLevel U)
test_records: GAPFILL_AB_PF5_TI1 (100004744482927, own test); GAPFILL_AB_PF5_TI2F (100004744487420, fresh F (v1.0.0))
notes: PFM batch 05 (sitting 3). Import: Completed successfully; 2 rows processed, 0 failed; IMPORT: PASS. REST read-back: codes 5 -> 6, added 1, removed 0, changed 0; type row unchanged: READBACK PASS. Export compare: RESULT PASS. Fresh tester notes (suggestions only, NOT applied): first REST read timed out once (WinError 10060), re-run fixed it: add a retry line for REST reads; stop the Step 2 block when a read rc is not 0; show MEANING/DESC defaults as shell variables
