task_code: ORA_CML_SET_UP_REFERENCE_TYPES
task_name: Manage Landed Cost Reference Types
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare + REST
depends_on: none
test_records: GAPFILL_AB_CM1_RT1 (own test, 100004744521647); GAPFILL_AB_CM1_RT2F (fresh F v1.0.0, 100004744525184)
notes: Cost Management batch 01 (sitting 1). Own test PASS first try (own: reference types 2 -> 3; fresh: 3 -> 4; existing changed 0). REST landedCostReferenceTypes count 1 (own and fresh). Fresh F PASS. Tester suggestions not applied: say how to check <SET> (--grep COMMON); code blocks write python3 (the placeholder line says use python on Windows). Minutes are batch shares.
