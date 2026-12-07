task_code: PJF_MANAGE_ASSET_CAPITALIZATION_PROJECT_STATUS_CONTROLS
task_name: Manage Asset Capitalization Project Status Controls
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.1)
route: FSM CSV (PJF_PROJECT_STATUSES + PJF_STATUS_LIST + translation + PJF_PROJECT_STATUS_CONTROLS + PJF_NEXT_ALLOW_STATUSES), round-trip copy of a user project status under a new name with the CAPITALIZE control enabled (clone_multi_top.py); read-back by second export
depends_on: none (an existing user project status to copy)
test_records: FSCRT_AA_GF_STA1 (100004744569225, own test); FSCRT_AA_GF_STAF (100004744569375, fresh F (v1.0.0)); FSCRT_AA_GF_STAR (100004743599925, fresh R (v1.0.1))
notes: PFM batch 19 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); 7 controls, CAPITALIZE Y, PredefinedFlag N, StartingStatusFlag N. Fresh F PASS; tester reported: DESC was used in Step 3 but not defined under Placeholders; Step 2 did not say which of several user statuses to prefer; fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
