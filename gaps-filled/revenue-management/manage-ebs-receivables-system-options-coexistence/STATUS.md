task_code: ORA_VRM_MANAGE_RECEIVABLES_SYSTEM_OPTIONS_IN_EBUSINESS_SUITE_FOR_COEXISTENCE
task_name: Manage E-Business Suite Receivables System Options for Coexistence
module: Revenue Management
status: screen-only
filled_by: AB
date: 2026-12-03
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 2
fresh_claude_pass: no (screen-only: nothing to load)
route: screen only (no FSM CSV, no REST)
depends_on: none
test_records: none
notes: Batch 06. Screen-only. Proof (2026-12-03): 1) CSV package checked: FSCR task-level export refused, CSVExportImportSupportedFlag N, no ZIP written; the lower-level create-export script refused too (same flag). 2) REST resource names tried (GET): revenueManagementSystemOptions, receivablesSystemOptionsForCoexistence, ebsReceivablesSystemOptions, revenueSystemOptions; each returned HTTP 404. Listed in revenue-management/screen-only.csv.
