task_code: CST_MANAGE_DEFAULT_COST_PROFILES
task_name: Manage Default Cost Profiles
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 6
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS with wording defects; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: own item category (REST itemCategories); cost organization with the signed-in account's Cost Accountant grant (AG COSTING)
test_records: GAPFILL_AB_CM5_CT1 (own test, 100004744525928); GAPFILL_AB_CM5_CT2F (fresh F v1.0.0, 100004744526839); GAPFILL_AB_CM5_CT3R (R v1.0.1, 100004743560815)
notes: Cost Management batch 05 (sitting 3). No retries. Safe because the row is for an own empty category only (a row without category, or with a used category, would change real defaults). Oracle stores EffectiveStartDate 0001/01/01 whatever is sent. Compares PASS (own: rows 3 -> 4; F: 4 -> 5; R: 5 -> 6; existing changed 0). no REST resource for the row (defaultCostProfiles, costDefaultProfiles HTTP 404); own categories read back by REST itemCategories count 1. Minutes are batch shares.
