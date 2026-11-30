task_code: CE_MANAGE_CASH_MANAGEMENT_PROFILE_OPTIONS
task_name: Manage Cash Management Profile Options
module: Cash Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (F PASS on v1.0.0, 1 wrong sentence; R PASS on v1.0.1, 2 wrong sentences; R2 PASS on v1.0.2, no wrong sentence)
route: FSM CSV (FND_APP_PROFILE_VALUE, USER level); read-back REST profileOptions userProfileOptionValues
depends_on: a test user (GAPFILL_AB_B11_* test users already present)
test_records: USER GAPFILL_AB_B11_U1 = N on CE_USE_EXISTING_BANK_BRANCH (100004744460075, own test; try 1 100004743505566 refused FND-4686, nothing created); USER GAPFILL_AB_B11_U2F = N (100004744459416, fresh F (v1.0.0)); USER GAPFILL_AB_B11_U3R = N (100004744459461, re-test R (v1.0.1)); CE_DISABLE_BANK_VAL USER GAPFILL_AB_B11_U1 = N (100004743500990, re-test R2 (v1.0.2))
notes: Cash Management batch 02 (sitting 1). Only USER-level values tested; SITE values never touched. LevelValue must be the user's SCIM id, not the user name (try 1 FND-4686). The export lists SITE values only, so REST is the read-back; export compare shows no change (expected). New script scripts/profile_user_value_package.py. F found the builder's duplicate check cannot work (export has no USER rows); skill and script docstring fixed in v1.0.1; REST reads now use limit=500 and print hasMore. R found 2 more wrong sentences (recovery check via export; hasMore not printed in Step 4), fixed in v1.0.2; R2 on a second option (CE_DISABLE_BANK_VAL) CE_DISABLE_BANK_VAL USER GAPFILL_AB_B11_U1 = N, ProcessId 100004743500990: PASS, no wrong sentence.
