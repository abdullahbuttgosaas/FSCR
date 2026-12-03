task_code: ORA_FOS_IMPORT_CUSTOMER
task_name: Import Customers
module: Cost Management
status: screen-only
filled_by: AB
date: 2026-12-03
minutes_to_write: 2
minutes_to_test: 1
waiting_minutes: 1
fresh_claude_pass: no (screen-only: nothing to load)
route: screen only (no FSM CSV, no REST)
depends_on: none
test_records: none
notes: Cost Management batch 06 (sitting 3). Screen-only. Proof (2026-12-03): 1) CSV package checked: FSCR task-level export of ORA_FOS_IMPORT_CUSTOMER refused, CSVExportImportSupportedFlag N, no ZIP written. 2) REST resource names tried (GET): importCustomers, customerImports, financialOrchestrationCustomers, fosCustomers; each returned HTTP 404. Listed in cost-management/screen-only.csv. Minutes are batch shares.
