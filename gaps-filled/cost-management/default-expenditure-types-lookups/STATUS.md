task_code: ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES_LOOKUPS
task_name: Manage Default Expenditure Types Lookups
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare + REST
depends_on: none (SCM common ModuleId read live from standardLookups ORA_RCS_COPY_ORG_STATUS)
test_records: GAPFILL_AB_CM1_LK1 / code GAPFILL_AB_CM1_LC1 (own test, 100004744525138); GAPFILL_AB_CM1_LK2F / code GAPFILL_AB_CM1_LC2F (fresh F v1.0.0, 100004743560068)
notes: Cost Management batch 01 (sitting 1). Own test PASS first try (own: types 4 -> 5, codes 4 -> 5; fresh: 5 -> 6 each; existing changed 0). REST standardLookups/<type>/child/lookupCodes count 1 (own and fresh). Fresh F PASS. Tester suggestions not applied: the code line of the compare prints the code and its type (one row); say inspect_export prints the zip name (never report it). Minutes are batch shares.
