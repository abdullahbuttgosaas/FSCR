task_code: EXM_MANAGE_EXPENSE_REPORT_APPROVAL_RULES
task_name: Manage Expense Approval Rules
module: Expenses
status: screen-only
filled_by: AB
date: 2026-11-30
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: n/a (screen-only: no CSV package and no REST route to test)
route: none: no FSM CSV package and no REST resource; expense approval rules are set in the approval rules page only
depends_on: none
test_records: none (read-only checks only)
notes: Expenses batch 06 (sitting 3). Proof (2026-11-30, read only): 1) CSV: read-only export of EXM_MANAGE_EXPENSE_REPORT_APPROVAL_RULES refused: 'CSVExportImportSupportedFlag: N', no ZIP. 2) REST approvalTasks GET 200: 13 tasks (supplier registration and profile change, internal supplier, requisition, purchasing document, negotiation and award, intake request, work confirmation, movement request, external purchase price, supplier spend authorization); none for Expenses, so the REST approvalRules route used for Procurement and Sourcing cannot hold expense rules. 3) REST GET, all HTTP 404: expenseApprovalRules, expenseReportApprovalRules, expenseApprovals, expenseReportApprovers. 4) Oracle docs: the 26D Financials REST 'All REST Endpoints' list, Expenses section, has no approval resource (read in full for the assessment, 2026-11-30). DECISION: screen-only (no CSV package and no REST create route). Nothing was created.
