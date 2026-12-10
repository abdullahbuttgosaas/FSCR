task_code: PJF_MANAGE_REGION_LAYOUTS
task_name: Manage Region Layouts
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 3
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (region layout header + translation + measure row), rows written in full; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_RL1 (100004744569949, own test); FSCRT_AA_GF_RLF (100004744570496) (stopped tester, not counted); FSCRT_AA_GF_RL2F (100004744580884, fresh F (v1.0.0))
notes: PFM batch 21 (sitting 11, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); user layout with one measure BRDN_COST#ACT, display order 1. The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
