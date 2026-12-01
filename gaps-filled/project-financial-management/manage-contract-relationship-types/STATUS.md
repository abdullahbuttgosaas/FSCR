task_code: OKC_MANAGE_CONTRACTS_RELATIONSHIP_TYPES
task_name: Manage Contract Relationship Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/OKC_RELATIONSHIP_TYPE/child/lookupCodes
depends_on: none (seeded lookup type OKC_RELATIONSHIP_TYPE, CustomizationLevel E)
test_records: GAPFILL_AB_PF3_RT1 (100004744485271, own test); GAPFILL_AB_PF3_RT2F (100004743527317, fresh F (v1.0.0))
notes: PFM batch 03 (sitting 2). New code in the seeded standard lookup type OKC_RELATIONSHIP_TYPE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 9 -> 10, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): the builder prints the full local ZIP path; say what to do when a ProcessId is printed but IMPORT: FAIL (run Step 4, do not import again); say the builder writes only the new rows even when the export holds all codes; one-line variable setup per block.
