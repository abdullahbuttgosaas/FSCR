task_code: PJF_MANAGE_SOURCE_PRODUCTS
task_name: Manage Source Applications
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 2
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE), new code in the seeded lookup type PJF_PM_PRODUCT_CODE; read-back REST standardLookups/PJF_PM_PRODUCT_CODE/child/lookupCodes and second export
depends_on: none (seeded lookup type PJF_PM_PRODUCT_CODE, CustomizationLevel E)
test_records: FSCRT_AA_GF_SA1 (100004743599103, own test); FSCRT_AA_GF_SAF (100004743600568, fresh F (v1.0.0))
notes: PFM batch 17 (sitting 9, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); REST codes 5 -> 6, type unchanged: READBACK PASS. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
