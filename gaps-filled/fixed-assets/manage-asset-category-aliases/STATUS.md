task_code: ORA_FA_MANAGE_ASSET_CATEGORY_ALIAS
task_name: Manage Asset Category Aliases
module: Fixed Assets
status: written
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: not run (written, unsafe to test)
route: FSM CSV (task export + import), export compare read-back (not run live)
depends_on: a deployed category key flexfield structure instance named in FA System Controls
test_records: none created (proof try GAPFILL_AB_F3_CA1 refused)
notes: unsafe to test: uses up a permanent slot. needs a Fixed Assets key flexfield structure and System Controls (uses up a permanent slot); proof try ProcessId 100004744500486 refused: Unable to find the StructureInstanceCode; nothing created
