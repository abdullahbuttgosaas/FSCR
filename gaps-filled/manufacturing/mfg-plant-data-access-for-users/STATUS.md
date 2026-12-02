task_code: ORA_RCS_MANAGE_MFG_PLANT_DATA_ACCESS_FOR_USERS
task_name: Manage Manufacturing Plant Data Access for Users
module: Manufacturing
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 5
minutes_to_test: 10
waiting_minutes: 1
fresh_claude_pass: yes (F v1.0.0 PASS; R v1.0.1 PASS; R2 v1.0.2 PASS; R3 v1.0.3 PASS with no wrong sentence)
route: REST dataSecurities POST, security context Manufacturing plant (no FSM CSV: task export refused, CSVExportImportSupportedFlag N); valid plants read live from child securityContextValues
depends_on: FND_CREATE_IMPLEMENTATION_USERS (own test user with role Production Supervisor, gap skill common-features/create-implementation-users)
test_records: GAPFILL_AB_MF1_U1 + Production Supervisor + TEST-WO (own, id 300000395660491); GAPFILL_AB_MF1_U2F + GoSaaS Inventory (F, 300000395687692); GAPFILL_AB_MF1_U3R + Test Inv Org N01 (R, 300000395741198); GAPFILL_AB_MF1_U4R + SCM Mfg - 002 (R2, 300000395387979); GAPFILL_AB_MF1_U5R + SCm Mfg Spark 02 (R3, 300000395741199). All test users @example.com, nobody signs in
notes: Manufacturing batch 01 (sitting 1). A grant to our own new test user is a new record nobody uses. Own try 1 refused (Seattle Manufacturing is a manufacturing plant but not in the context list: LOV_SecurityContextValue no matching row; nothing created); try 2 created. Three wording rounds on how Oracle's plant list is built (codes and names; one entry when code = name; not every plant listed); the last re-test found no wrong sentence. Users cannot be deleted; they have no sign-in.
