task_code: EXM_MANAGE_EXPENSE_AUDIT_LIST_MEMBERS
task_name: Manage Expense Audit List Membership
module: Expenses
status: screen-only
filled_by: AB
date: 2026-11-30
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: n/a (screen-only: no CSV package and no REST route to test)
route: none: no FSM CSV package and no REST resource; audit list members are added on the page only
depends_on: none
test_records: none (read-only checks only)
notes: Expenses batch 06 (sitting 3). Proof (2026-11-30, read only): 1) CSV: read-only export of EXM_MANAGE_EXPENSE_AUDIT_LIST_MEMBERS refused: 'CSVExportImportSupportedFlag: N', no ZIP. 2) REST GET (fscmRestApi 11.13.18.05), all HTTP 404: expenseAuditListMembers, expenseAuditLists, expenseAuditList, expenseAuditListMemberships, auditListMembers, expenseAuditors (assessment run of the same day also 404: expenseAuditListRules, expenseAuditRules, expenseAuditSelectionRules). expensePersons GET 200 but is a read-only person view (GET only in Oracle's 26D Expenses REST list). 3) Oracle docs: the 26D Financials REST 'All REST Endpoints' list, Expenses section, has no audit list resource (read in full for the assessment, 2026-11-30). The audit list RULES (which reports go to audit) are a separate task with a CSV route, tested as manage-expense-audit-list-rules. DECISION: screen-only (no CSV package and no REST create route). Nothing was created.
