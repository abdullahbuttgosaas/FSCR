task_code: ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS
task_name: Manage User-Defined Rules for Payables
module: Payables
status: written
filled_by: AK
date: 2026-12-07
minutes_to_write: 7
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: no (not run: unsafe to test)
route: FSM setup CSV import, ORA_RULE_UPLOADS.csv + 9 child CSVs (one rule set per seeded workflow); no REST resource found
depends_on: AP_MANAGE_INVOICE_HOLDS_AND_RELEASES (the hold the rule applies); a working rule set export (the template structure)
test_records: none (not loaded)
notes: unsafe to test: the top record is the rule set of one seeded workflow (WorkflowCode), not a record with a FSCRT_AK_ name; this environment has none (export 0 rows), and creating it turns on user-defined hold rules for every eligible invoice of every business unit at validation (a wrong deployment can stop or change invoice validation for everyone). An import cannot delete it, so it cannot be put back to "no rule set" (test-and-restore impossible: the old value is absent). Safe when: a private test environment, or the environment owner approves a rule set for the workflow (then one inactive test rule with an impossible condition).
