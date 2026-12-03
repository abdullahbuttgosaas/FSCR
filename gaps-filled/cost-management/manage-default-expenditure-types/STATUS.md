task_code: ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES
task_name: Manage Default Expenditure Types
module: Cost Management
status: written
filled_by: AB
date: 2026-12-03
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: no (not tested: unsafe)
route: FSM CSV (task-level export VERIFIED; import GUESS)
depends_on: an existing project expenditure type (Project Financial Management); environment owner's written approval
test_records: none (no load)
notes: Cost Management batch 04 (sitting 2). written (unsafe to test): the task has only the 4 seeded SCM transaction type rows (RCS_PRJ_MATERIAL, RCS_PRJ_WO_HEADER, RCS_PRJ_LABOR_RESOURCE, RCS_PRJ_NON_LABOR_RESOURCE), so no new PREFIX row is possible; a test can only set the default expenditure type on a shared seeded row, used by every project-tracked SCM transaction of that type. Old value is empty on all 4 (export 2026-12-03) and an FSM CSV import is not known to clear a value back to empty, so it cannot be put back (test-and-restore not possible). Safe when: an environment we own, or proof that an empty ExpenditureTypeName import clears the value. No REST resource (defaultExpenditureTypes HTTP 404).
