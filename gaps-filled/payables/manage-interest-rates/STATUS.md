task_code: AP_MANAGE_INTEREST_RATES
task_name: Manage Interest Rates
module: Payables
status: written
filled_by: AK
date: 2026-11-26
minutes_to_write: 6
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: no (not run: unsafe to test)
route: FSM setup CSV import, AP_INTEREST_PERIOD.csv; no REST resource
depends_on: approval of the environment owner for a global rate period
test_records: none (not loaded)
notes: unsafe to test: an interest period has no name/code column, so it cannot carry the FSCRT_AK_ name the pack requires (CLAUDE.md rule 2), and it is a permanent row of the single global rate table used by every business unit's interest invoices; records may not be deleted, so it cannot be put back, and test-and-restore does not apply (it adds a period, it changes no existing value). Safe when: the environment owner approves one far-future non-overlapping test period (e.g. a month in 2099), or a private test environment is used.
