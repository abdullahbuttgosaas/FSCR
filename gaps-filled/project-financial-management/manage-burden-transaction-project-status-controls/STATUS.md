task_code: PJF_MANAGE_BURDEN_TRANSACTION_PROJECT_STATUS_CONTROLS
task_name: Manage Burden Transaction Project Status Controls
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 2
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.1, no wrong sentence)
route: FSM CSV (PJF_PROJECT_STATUSES + PJF_STATUS_LIST + translation + PJF_PROJECT_STATUS_CONTROLS + PJF_NEXT_ALLOW_STATUSES), round-trip copy of a user project status under a new name with the GENERATE_BURDEN control enabled (clone_multi_top.py); read-back by second export
depends_on: none (an existing user project status to copy)
test_records: FSCRT_AA_GF_STB1 (100004744569254, own test); FSCRT_AA_GF_STBF (100004744569437, fresh F (v1.0.1))
notes: PFM batch 19 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); 7 controls, GENERATE_BURDEN Y, PredefinedFlag N, StartingStatusFlag N. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
