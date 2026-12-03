task_code: ORA_FOS_MANAGE_SYSTEM_OPTIONS
task_name: Manage Supply Chain Financial Orchestration System Options
module: Cost Management
status: written
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: no (not load-tested: unsafe)
route: FSM CSV (export only) and REST financialOrchestrationSystemOptions (read)
depends_on: none
test_records: none (no load)
notes: Cost Management batch 06 (sitting 3). Written, unsafe to test: the task holds exactly one global row (NativeSystemCode NATIVE, export and REST both show 1 row); no own-name row can be added, so any load updates the shared row that every flow uses, and this work may never edit an existing record. Safe on an environment we own, or as test-and-restore with the owner's written approval. Minutes are batch shares.
