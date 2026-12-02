task_code: CST_MANAGE_COST_ELEMENTS
task_name: Manage Cost Elements
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: none
test_records: GAPFILL_AB_CM1_CE1 (OVERHEAD, set COMMON) (own test, 100004743559600); GAPFILL_AB_CM1_CE2F (fresh F v1.0.0, 100004743560046)
notes: Cost Management batch 01 (sitting 1). Own test PASS first try (own: cost elements 25 -> 26; fresh: 26 -> 27; existing changed 0). no REST resource (costElements HTTP 404). Fresh F PASS. Tester suggestions not applied: list the analysis group file's columns in Step 1; say the log also shows a Cost Analysis Group Element object. Minutes are batch shares.
