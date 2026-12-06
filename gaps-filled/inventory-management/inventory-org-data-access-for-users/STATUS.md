task_code: ORA_FUN_MANAGE_INVENTORY_ORGANIZATION_DATA_ACCESS_FOR_USERS
task_name: Manage Inventory Organization Data Access for Users
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-06
minutes_to_write: 5
minutes_to_test: 6
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: REST dataSecurities POST, security context Inventory organization (no FSM CSV: task export refused, no ZIP); valid organization codes read live from child securityContextValues
depends_on: FND_CREATE_IMPLEMENTATION_USERS (own test user with role Warehouse Operator, gap skill common-features/create-implementation-users)
test_records: user GAPFILL_AB_IN6_U1 + Warehouse Operator + TESTN01 (own, assignment id 300000395762828; try 1 with the organization name refused, nothing created); user GAPFILL_AB_IN6_U2F + Warehouse Operator + TESTN01 (fresh F, 300000395838522). Both users @example.com, nobody signs in
notes: Inventory Management batch 10 (sitting 6, AB). A grant to an own new test user is a new record nobody uses. Unlike the manufacturing plant context, the inventory organization context list holds organization CODES only (129-130 entries, none with a space); the organization name was refused (LOV_SecurityContextValue no matching row). F read back by Claude (Userrf filter, count 1, active). Tester notes kept as suggestions: counts in Step 1 and Prerequisite 3 grow (69 -> 70, 129 -> 130); say python for python3 near the placeholders; Prerequisite 1 needs only the single-user read of Step 6.
