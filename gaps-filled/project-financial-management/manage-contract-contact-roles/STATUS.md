task_code: OKC_MANAGE_CONTRACTS_CONTACT_ROLES
task_name: Manage Contract Contact Roles
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/OKC_PARTY_CONTACT_ROLE/child/lookupCodes
depends_on: none (seeded lookup type OKC_PARTY_CONTACT_ROLE, CustomizationLevel E)
test_records: GAPFILL_AB_PF3_CT1 (100004744484500, own test); GAPFILL_AB_PF3_CT2F (100004743527287, fresh F (v1.0.0))
notes: PFM batch 03 (sitting 2). New code in the seeded standard lookup type OKC_PARTY_CONTACT_ROLE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 9 -> 10, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): a ready line MEANING="${CODE//_/ }"; say to create RUN, check it is empty and outside git; Step 2 could say 'expect N codes = rows in the before-export'; shared variables in one block repeated in every step.
