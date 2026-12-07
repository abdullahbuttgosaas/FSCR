task_code: ORA_ARB_SETUP_BILL_MANAGEMENT_REGISTRATION
task_name: Manage Bill Management Registration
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
notes: Unsafe: REST billManagementUsers registers a customer contact (Name, EmailAddress, AccountNumber): a new sign-in identity and an email invitation; also needs a customer account number (none on REST-made test customers).
