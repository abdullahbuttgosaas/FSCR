task_code: AR_MANAGE_SALESPERSON_ACCOUNT_REFERENCES
task_name: Manage Salesperson Account References
module: Receivables
status: written
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: n/a (unsafe to test)
route: REST (read verified), create written only
depends_on: the owner's written approval
test_records: none (not loaded)
notes: Unsafe: REST salespersonReferenceAccounts (200, 0 rows) needs an existing salesperson; no salesperson REST (5 names 404), and an own salesperson needs a new HR person; adding accounts to a real salesperson changes their accounting.
