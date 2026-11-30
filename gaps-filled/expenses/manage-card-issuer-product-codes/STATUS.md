task_code: EXM_MANAGE_DETAIL_TRANSACTION_CODES
task_name: Manage Corporate Card Issuer Product Codes
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (fresh F (v1.0.0) PASS; final round found no wrong sentence)
route: FSM CSV (Financials generic lookup package, module scope EXM) + REST standardLookups/EXM_MC_PRODUCT_CODE/child/lookupCodes read-back
depends_on: none (seeded extensible lookup type EXM_MC_PRODUCT_CODE, found by REST)
test_records: GAPFILL_AB_E3_MPC1 (100004743494512, own test); GAPFILL_AB_E3_MPC2F (100004743494779, fresh F (v1.0.0))
notes: Expenses batch 03 (sitting 2). Own test PASS: 1 row processed, 0 failed; REST EXM_MC_PRODUCT_CODE codes 26 -> 27, type unchanged, READBACK PASS. Round F (v1.0.0): PASS, no wrong sentence. Run after the audit lookup fresh test (same module scope). Suggestions NOT applied: say the export row count (all Expenses types) is not the REST code count of the one type; say export-before counts grow after earlier tests.
