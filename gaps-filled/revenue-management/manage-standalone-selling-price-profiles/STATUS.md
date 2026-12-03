task_code: ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES
task_name: Manage Standalone Selling Price Profiles
module: Revenue Management
status: failed
filled_by: AB
date: 2026-12-03
minutes_to_write: 7
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: not run (no working own test)
route: FSM CSV (rows written in full)
depends_on: a working profile row to copy (none exists)
test_records: tries: ProcessId 100004744539365, 100004744540131, 100004743566268 (all FND_CMN_ENTR_VLUE); nothing created
notes: Batch 05. FAILED after 3 tries: every try refused with You must enter a value, naming no column; export empty; lookup codes unreadable. Next step: make ONE profile on the screen, export, copy its row values. Details in SKILL.md Rules.
