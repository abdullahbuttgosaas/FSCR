task_code: AR_MANAGE_RECEIVABLES_SPECIALIST_ASSIGNMENT_RULES
task_name: Manage Receivables Specialist Assignment Rules
module: Receivables
status: screen-only
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: n/a (screen-only, nothing created)
route: none (no FSM CSV, no REST resource); Setup and Maintenance page only
depends_on: collectors / specialists and assignment rule sets
test_records: none
notes: Receivables batch 14 (sitting 7). screen-only. Proof (read only, 2026-12-07): (1) FSCR read-only export of AR_MANAGE_RECEIVABLES_SPECIALIST_ASSIGNMENT_RULES: 'CSVExportImportSupportedFlag is N', no ZIP. (2) REST GET, all HTTP 404: receivablesSpecialistAssignmentRules, receivablesSpecialistRules, collectorAssignmentRules, collectionsAssignmentRules, receivablesAssignmentRules, crm assignmentRules (crm territories exists but is sales territories, not specialist rules). Same reason in screen-only.csv.
