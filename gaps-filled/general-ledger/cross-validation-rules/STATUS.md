task_code: ORA_GL_CREATE_CROSS_VALIDATION_RULES_IN_SPREADSHEET
task_name: Create Cross Validation Rules in Spreadsheet
module: General Ledger
status: screen-only
filled_by: SS
date: 03/12/2026
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: not run (no route)
route: none (screen or ADFdi spreadsheet)
depends_on: 
test_records: none created
notes: Both CSV tasks (this one and GL_MANAGE_CROSS-VALIDATION_RULES) export only key flexfield structure files, no rule files; REST crossValidationRules / glCrossValidationRules / crossValidationRulesLOV return 404. Screen or ADFdi spreadsheet only; a test rule must be disabled.
