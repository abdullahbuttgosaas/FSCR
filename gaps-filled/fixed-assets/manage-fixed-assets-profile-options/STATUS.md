task_code: FA_MANAGE_FIXED_ASSETS_PROFILE_OPTIONS
task_name: Manage Fixed Assets Profile Options
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (U2F pass v1.0.0, fixed; U3R pass v1.0.1, fixed; U4R pass v1.0.2, no wrong sentence)
route: FSM CSV (FND profile option package, parent row + one USER value), REST userProfileOptionValues read-back
depends_on: an FA profile option with USER level enabled and updatable (ORA_FA_ENABLE_GASB34); an own test user with no roles (SCIM id as LevelValue)
test_records: USER values Y for GAPFILL_AB_B11_U1, GAPFILL_AB_B11_U2F, GAPFILL_AB_B11_U3R, GAPFILL_AB_B11_U4R
notes: only USER level for own test users; SITE never touched (stayed empty); the export lists the option only after a first import and never shows USER values; builder takes the parent row from REST when the export has none
