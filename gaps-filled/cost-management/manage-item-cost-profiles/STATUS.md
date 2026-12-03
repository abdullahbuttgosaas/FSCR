task_code: CST_MANAGE_ITEM_COST_PROFILE
task_name: Manage Item Cost Profiles
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 7
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS with wording defects; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: own item (REST itemsV2); cost organization with the signed-in account's Cost Accountant grant (AG COSTING)
test_records: GAPFILL_AB_CM5_IT1 (own test, 100004744526714; try 1 refused 100004743560658, nothing created); GAPFILL_AB_CM5_IT2F (fresh F v1.0.0, 100004744527602); GAPFILL_AB_CM5_IT3R (R v1.0.1, 100004744527659)
notes: Cost Management batch 05 (sitting 3). Own try 1 without CreationSourceCode refused JBO-27014 (CreationSourceCode required), nothing created (compare); try 2 with MANUAL passed. Safe because the row is for an own item with no stock. Compares PASS (own: rows 194 -> 195; F: 195 -> 196; R: 196 -> 197; existing changed 0). no REST resource for the row (itemCostProfiles, costProfiles HTTP 404); own items read back by REST itemsV2 count 2. Minutes are batch shares.
