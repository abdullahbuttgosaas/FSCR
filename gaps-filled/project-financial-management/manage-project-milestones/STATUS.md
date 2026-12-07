task_code: PJT_MANAGE_MILESTONES
task_name: Manage Milestones
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 2
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE), new code in the seeded lookup type PJT_REQMT_MILESTONE; read-back REST standardLookups/PJT_REQMT_MILESTONE/child/lookupCodes and second export
depends_on: none (seeded lookup type PJT_REQMT_MILESTONE, CustomizationLevel U)
test_records: FSCRT_AA_GF_MS1 (100004744569269, own test); FSCRT_AA_GF_MSF (100004744569338, fresh F (v1.0.0))
notes: PFM batch 19 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); REST codes 3 -> 4, type unchanged: READBACK PASS. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
