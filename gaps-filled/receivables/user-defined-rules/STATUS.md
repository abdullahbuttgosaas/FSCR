task_code: ORA_MANAGE_USER_DEFINED_RULES_FOR_RECEIVABLES
task_name: Manage User-Defined Rules for Receivables
module: Receivables
status: screen-only
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: n/a (screen-only, nothing created)
route: none (no FSM CSV, no REST resource); Setup and Maintenance page only
depends_on: none
test_records: none
notes: Receivables batch 15 (sitting 7). screen-only. Proof (read only, 2026-12-07): (1) FSCR read-only export of ORA_MANAGE_USER_DEFINED_RULES_FOR_RECEIVABLES: 'CSVExportImportSupportedFlag is N', no ZIP. (2) REST GET, all HTTP 404: userDefinedRules, receivablesUserDefinedRules, receivablesRules, businessRules. Same reason in screen-only.csv.
