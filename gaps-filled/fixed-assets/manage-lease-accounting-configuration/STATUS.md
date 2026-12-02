task_code: ORA_MANAGE_LEASE_ACCOUNTING_CONFIGURATION
task_name: Manage Lease Accounting Configuration
module: Fixed Assets
status: written
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: not run (written, unsafe to test)
route: FSM CSV (task export + import), export compare read-back (not run live)
depends_on: Lease Accounting system options for a business unit with a ledger
test_records: none created (proof try GAPFILL_AB_F4_DI1 refused)
notes: unsafe to test: changes a shared setting that cannot be put back. needs Lease Accounting system options for a business unit (shared setting that cannot be put back); proof try ProcessId 100004744498735 refused: FUN_FUNCON_DISC_IND_SYS_SET_ER (system options needed first); FUN_FUNCON_DISC_LINES_START_DT; nothing created
