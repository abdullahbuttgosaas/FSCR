task_code: CST_MANAGE_COST_COMPONENT_MAPPINGS
task_name: Manage Cost Component Mappings
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS; v1.0.1 adds a missing command; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: CST_MANAGE_COST_ELEMENTS (own cost element)
test_records: GAPFILL_AB_CM3_MP2 (own test, 100004743559884; try 1 MP1 refused 100004743559852, nothing created); GAPFILL_AB_CM3_MP4F (fresh F v1.0.0, 100004744521861); GAPFILL_AB_CM3_MP5R (R v1.0.1, 100004744526510)
notes: Cost Management batch 03 (sitting 2). Own try 1 GAPFILL_AB_CM3_MP1 without ObjectVersionNumber (ProcessId 100004743559852) refused 'Insufficient data received from the service' for all 3 objects, nothing created (compare); try 2 with ObjectVersionNumber 1 on every row passed. Fresh F PASS but had to read component codes by own means (--grep hides them): v1.0.1 adds the --rows 40 command; R PASS. Compares PASS (own: groups 4 -> 5, component rows 18 -> 19; fresh: 5 -> 6, 19 -> 20; R: 6 -> 7, 20 -> 21; existing changed 0). no REST resource (costComponentMappings, costComponentGroups HTTP 404). Minutes are batch shares.
