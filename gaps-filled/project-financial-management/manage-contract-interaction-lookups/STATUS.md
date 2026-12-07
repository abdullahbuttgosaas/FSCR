task_code: OKC_MANAGE_CONTRACTS_INTERACTION_STANDARD_LOOKUPS
task_name: Manage Contract Interaction Standard Lookups
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 2
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE), new code in the seeded lookup type ZMM_INTERACTION_TYPE (scope also ZMM_INTERACTION_OUTCOME_CODE); read-back REST standardLookups/ZMM_INTERACTION_TYPE/child/lookupCodes and second export
depends_on: none (seeded lookup type ZMM_INTERACTION_TYPE, CustomizationLevel U)
test_records: FSCRT_AA_GF_CI1 (100004744569287, own test); FSCRT_AA_GF_CIF (100004743601887, fresh F (v1.0.0))
notes: PFM batch 19 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); REST codes 7 -> 8, type unchanged: READBACK PASS. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
