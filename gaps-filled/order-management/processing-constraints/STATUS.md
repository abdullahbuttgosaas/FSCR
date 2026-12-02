task_code: DOO_MANAGE_PROCESS_CONSTRAINTS
task_name: Manage Processing Constraints
module: Order Management
status: tested
filled_by: AK
date: 2026-12-01
minutes_to_write: 8
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (F pass, no wording change needed)
route: FSM CSV (task-level export/import)
depends_on: DOO_MANAGE_STATUS_VALUES (own status code used as the only matching value)
test_records: FSCRT_AK_GF_PC1 (record set AKGFRS1, rule set AKGFVT1), FSCRT_AK_GF_PCF (AKGFRSF, AKGFVTF); all disabled, one-day dates, matching only own test status
notes: Record set and validation rule set short names are capped at 7 characters (DOO_CNTRS_SHRT_NAME_LENGTH), so they cannot hold the prefix; the user approved 7-character own codes (initials+GF+3) and the builder got an --own-code option. Constraint and condition are loaded disabled so no real order is affected. Own test (try 2) and fresh test F passed; 0 existing changed. retest_after_wording_fix: not needed (no wording change)
