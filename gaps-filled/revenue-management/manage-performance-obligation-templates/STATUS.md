task_code: ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES
task_name: Manage Performance Obligation Templates
module: Revenue Management
status: failed
filled_by: AB
date: 2026-12-03
minutes_to_write: 8
minutes_to_test: 6
waiting_minutes: 6
fresh_claude_pass: not run (no working own test)
route: FSM CSV (rows written in full)
depends_on: a working template row to copy (none exists)
test_records: tries: ProcessId 100004744535792 (FND_CMN_CMPLT_FLDS), 100004744540055 (JBO-26041), 100004744535806 (JBO-26041 with who columns); nothing created
notes: Batch 05. FAILED after 3 tries. Export is empty (no row to copy); the lookups behind SatisfactionMethod, AllocBasis and ClassificationCode cannot be read by REST, so valid codes are unknown. Next step: make ONE template on the screen, export, copy its row values into a new PREFIX row. Details in SKILL.md Rules.
