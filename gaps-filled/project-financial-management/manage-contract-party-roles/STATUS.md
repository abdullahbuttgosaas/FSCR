task_code: OKC_MANAGE_CONTRACTS_PARTY_ROLES
task_name: Manage Contract Party Roles
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/OKC_PARTY_ROLE/child/lookupCodes
depends_on: none (seeded lookup type OKC_PARTY_ROLE, CustomizationLevel E)
test_records: GAPFILL_AB_PF3_PR1 (100004744483654, own test); GAPFILL_AB_PF3_PR2F (100004743527302, fresh F (v1.0.0))
notes: PFM batch 03 (sitting 2). New code in the seeded standard lookup type OKC_PARTY_ROLE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 6 -> 7, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): say 'use the defaults if no MEANING or DESC is given'; note the row count shows 2 lines (XML not counted); one variable block at the top; tell the user to create RUN with mkdir -p.
