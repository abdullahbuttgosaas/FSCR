task_code: ORA_PJT_MANAGE_REQUIREMENT_STATUSES
task_name: Manage Project Requirement Statuses
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 2
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE), new code in the seeded lookup type PJT_REQMT_STATUS; read-back REST standardLookups/PJT_REQMT_STATUS/child/lookupCodes and second export
depends_on: none (seeded lookup type PJT_REQMT_STATUS)
test_records: FSCRT_AA_GF_RQS1 (100004743604015, own test); FSCRT_AA_GF_RQSF (100004743602825) (stopped tester, not counted); FSCRT_AA_GF_RQS2F (100004744583003, fresh F (v1.0.0))
notes: PFM batch 22 (sitting 11, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); REST codes 7 -> 8, type unchanged: READBACK PASS. The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
