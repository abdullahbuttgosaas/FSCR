task_code: ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD
task_name: Manage Project Standard Cost Collection Flexfield: Grants Management
module: Project Financial Management
status: failed
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: n/a (failed)
route: FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py and --parent-json (flexfield row read by REST); read-back by second export
depends_on: a character value set (Text 150, read live) and a column registered for PROJECTS_STD_COST_COLLECTION
test_records: none created (all 3 tries refused by Oracle, FND-2637)
notes: Batch 20. Try 1 ATTRIBUTE10: ProcessId 100004744544648, 0 rows processed, FND-2637 not a registered column, nothing created. Try 2 ATTRIBUTE_CHAR2: ProcessId 100004744544743, 0 rows processed, FND-2637 not a registered column, nothing created. Try 3 PJC_ATTRIBUTE1: ProcessId 100004744545583, 0 rows processed, FND-2637 not a registered column, nothing created. Proven cause: FND-2637 for every column tried; no registered column is known for PROJECTS_STD_COST_COLLECTION. Next step: make one context with one segment on the screen, export, copy its ColumnName (SKILL.md 'Known blocker'). Round trip impossible (no record exists).
