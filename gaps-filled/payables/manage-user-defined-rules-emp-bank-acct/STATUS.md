task_code: ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS
task_name: Manage User-Defined Rules for Employee Bank Account Approvals
module: Payables
status: written
filled_by: AK
date: 2026-12-07
minutes_to_write: 5
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: no (not run: unsafe to test)
route: FSM setup CSV import, ORA_RULE_UPLOADS.csv + 9 child CSVs (one rule set per seeded workflow); no REST resource found
depends_on: privilege IBY_MANAGE_BANK_ACCOUNT_APPROVALS_PRIV; an approver user or group; a working rule set export (the template structure)
test_records: none (not loaded)
notes: unsafe to test: the top record is the rule set of one seeded workflow (WorkflowCode), not a record with a FSCRT_AK_ name; this environment has none (export 0 rows). Uploading it is the opt-in to employee bank account approvals: every employee's bank account change on Personal Payment Methods then goes to approval for everyone, and HDL loads of bank accounts are no longer allowed. An import cannot delete it, so it cannot be put back (test-and-restore impossible: the old value is absent). Safe when: a private test environment, or the owner has already opted in and approves one inactive test rule.
