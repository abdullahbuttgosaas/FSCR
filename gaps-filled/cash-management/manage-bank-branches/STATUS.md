task_code: CE_MANAGE_BANK_BRANCHES
task_name: Manage Bank Branches
module: Cash Management
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0 with wording notes; fixed; re-test R PASS on v1.0.1, no wrong sentence)
route: FSM CSV (BANK_BRANCH; CE_BRANCH_INFORMATION filled by Oracle); read-back also REST cashBankBranches GET
depends_on: CE_MANAGE_BANKS (an own test bank)
test_records: GAPFILL_AB_C1_BR1 on GAPFILL_AB_C1_BK1, number 123456780 (100004744459011, own test; try 1 100004744458240 refused, nothing created); GAPFILL_AB_C1_BR2F on GAPFILL_AB_C1_BK1, 987654320 (100004743499896, fresh F (v1.0.0)); GAPFILL_AB_C1_BR3R on GAPFILL_AB_C1_BK2F, 314159265 (100004743505678, re-test R (v1.0.1))
notes: Cash Management batch 01 (sitting 1). Try 1 refused FND_CMN_REQ_ATTRIB_API_SERV (Branch Number required for US); nothing created (compare showed only the try-2 row). Try 2 with a made-up 9-digit number that passes the US check digit: PASS; compare PASS in both files (16 -> 17); REST count 1. F PASS; partial totals quotes, bank skill path and counts fixed in v1.0.1; R PASS, no wrong sentence. Suggestions NOT applied: no-ZIP folder wording, column-count print, check that BRNUM is unused, redirect REST output to a file (harmless).
