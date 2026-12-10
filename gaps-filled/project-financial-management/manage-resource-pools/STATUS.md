task_code: PJR_MANAGE_RESOURCE_POOLS
task_name: Manage Resource Pools
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (resource pool + translation + hierarchy row), rows written in full, no manager (no person named); read-back by second export
depends_on: none (parent pool All Resources, seeded)
test_records: FSCRT_AA_GF_RP1 (100004743603321, own test); FSCRT_AA_GF_RPF (100004743604209) (stopped tester, not counted); FSCRT_AA_GF_RP2F (100004743613639, fresh F (v1.0.0))
notes: PFM batch 21 (sitting 11, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); resource class PEOPLE, parent All Resources, no manager. The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
