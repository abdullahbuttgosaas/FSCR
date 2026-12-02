task_code: CST_MANAGE_COST_ANALYSIS_GROUPS
task_name: Manage Cost Analysis Groups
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
test_records: GAPFILL_AB_CM1_AG1 / code GAPFILL_AB_CM1_AC1 (own test, 100004744524731); GAPFILL_AB_CM1_AG2F / code GAPFILL_AB_CM1_AC2F (fresh F v1.0.0, 100004743559632)
notes: Cost Management batch 01 (sitting 1). Own test PASS first try (own: groups 1 -> 2, codes 1 -> 2; fresh: 2 -> 3 each; existing changed 0). no REST resource (costAnalysisGroups, costAnalysisCodes HTTP 404). Fresh F PASS. Tester suggestions not applied: Step 1 row counts read as fixed (the skill says counts grow); say the code row is counted under the group in the log. Minutes are batch shares.
