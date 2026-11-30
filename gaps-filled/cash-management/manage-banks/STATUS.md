task_code: CE_MANAGE_BANKS
task_name: Manage Banks
module: Cash Management
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0 with wording notes; fixed; re-test R PASS on v1.0.1, no wrong sentence)
route: FSM CSV (CE_BANK_INFO); read-back also REST cashBanks GET
depends_on: none (new stand-alone bank)
test_records: GAPFILL_AB_C1_BK1 US (100004744458104, own test); GAPFILL_AB_C1_BK2F US (100004744458673, fresh F (v1.0.0)); GAPFILL_AB_C1_BK3R US (100004744460058, re-test R (v1.0.1))
notes: Cash Management batch 01 (sitting 1). Own test PASS first try: 1 row processed, 0 failed; export compare PASS (17 -> 18); REST cashBanks count 1. F PASS; tester found partial log-line quotes and an unclear row count; fixed in v1.0.1; R PASS, no wrong sentence. Suggestions NOT applied: print the column count in Step 1; show export exit codes. REST cashBanks also allows POST (not used).
