task_code: ORA_FLA_MANAGE_PROPERTY_CONFIGURATION
task_name: Manage Property Configuration
module: Fixed Assets
status: written
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: not run (written, unsafe to test)
route: FSM CSV (task export + import), export compare read-back (not run live)
depends_on: a business unit with Lease Accounting system options; property type and level lookup codes
test_records: none created (proof try GAPFILL_AB_F3_PT1 refused)
notes: unsafe to test: changes a shared setting that cannot be put back. needs a business unit with Lease Accounting system options (shared setting that cannot be put back); proof try ProcessId 100004743540875 refused: FUN_SER_VALID_BU_ERR; FUN_FLA_VALID_PROPTYPE_NAM_ERR; UOM not valid; nothing created
