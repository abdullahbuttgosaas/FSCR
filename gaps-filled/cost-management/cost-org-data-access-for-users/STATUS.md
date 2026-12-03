task_code: ORA_CST_MANAGE_COST_ORG_DATA_ACCESS
task_name: Manage Cost Organization Data Access for Users
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 6
minutes_to_test: 4
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: REST dataSecurities (POST, read back); no FSM CSV
depends_on: own test user with Cost Accountant (common-features/create-implementation-users); own cost organization (CST_MANAGE_COST_ORGANIZATIONS)
test_records: GAPFILL_AB_CM4_U1 -> GAPFILL_AB_CM4_CO1 (own test, REST POST HTTP 201); GAPFILL_AB_CM4_U2F -> GAPFILL_AB_CM4_CO1 (fresh F v1.0.0, REST POST HTTP 201)
notes: Cost Management batch 04 (sitting 2). Task level neither: FSCR export refused (flag N, no ZIP); the route is REST dataSecurities, as for Manufacturing plant data access. New cost organizations appear at once in the context value list by name. Read-backs PASS (own: grants of GAPFILL_AB_CM4_U1 0 -> 1; F: grants of GAPFILL_AB_CM4_U2F 0 -> 1 (read back by AB, active); existing changed 0). REST dataSecurities (POST + read back by Userrf); no FSM CSV (task export refused, CSVExportImportSupportedFlag N). Minutes are batch shares.
