task_code: PJF_MANAGE_DEFAULT_INTEREST_RATE_SCHEDULE_ON_PROJECT_TYPES
task_name: Manage Default Interest Rate Schedule on Project Types
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 9
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.1)
route: FSM CSV (PJF_PROJ_TYPE_CAP_INT_RATE_SCH), edit of the one row of an OWN capital project type made for the test (RateSchName set); read-back by second export (only that row changed)
depends_on: PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES (own capital type FSCRT_AA_GF_PTI1, made first, ProcessId 100004743598835); PJC_MANAGE_CAPITALIZED_INTEREST_RATE_SCHEDULES (own schedule FSCRT_AA_GF_CIS1)
test_records: FSCRT_AA_GF_PTI1 (100004744569318, own test); FSCRT_AA_GF_PTIF (100004744570097, fresh F (v1.0.0)); FSCRT_AA_GF_PTIR (100004743603160, fresh R (v1.0.1))
notes: PFM batch 20 (sitting 10, AA). Own test IMPORT PASS; second export: only the own type's row changed (changed 1, added 0, removed 0); schedule FSCRT_AA_GF_CIS1 set on own type (was empty); no other type changed. Fresh F PASS; tester reported: the export was said to list only capital project types (it lists every type, so 'listed' does not prove a capital type); '17 rows, all empty' and 'no other type has a schedule' read as fixed facts; the worked example said 'NAME free' and Step 4 said 'try again with a NEW name' (copied from the create template); fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
