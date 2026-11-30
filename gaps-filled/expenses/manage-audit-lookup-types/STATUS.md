task_code: EXM_MANAGE_AUDIT_LOOKUP_TYPES
task_name: Manage Expense Report Auditing Lookup Types
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (fresh F (v1.0.0) PASS; final round found no wrong sentence)
route: FSM CSV (Financials generic lookup package, module scope EXM) + REST standardLookups/EXM_AUDIT_REASON/child/lookupCodes read-back
depends_on: none (seeded extensible lookup type EXM_AUDIT_REASON, found by REST standardLookups q=LookupType LIKE '%EXM%')
test_records: GAPFILL_AB_E3_ARS1 (100004743491667, own test); GAPFILL_AB_E3_ARS2F (100004743491754, fresh F (v1.0.0))
notes: Expenses batch 03 (sitting 2). Own test PASS: 1 row processed, 0 failed; REST EXM_AUDIT_REASON codes 25 -> 26, type unchanged, READBACK PASS. Round F (v1.0.0): PASS, no wrong sentence. Suggestions NOT applied: say the export row count (all Expenses types) is not the REST code count of the one type; say export-before counts grow after earlier tests.
