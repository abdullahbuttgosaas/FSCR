task_code: ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS
task_name: Manage Project Attribute Defaults
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 10
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: yes (F v1.0.0 PASS with an undefined placeholder; fixed v1.0.1; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: an own project-tracked inventory organization (INV_MANAGE_INVENTORY_ORGANIZATIONS CSV, helper scripts/project_plant_row.py); an active project (read live)
test_records: GAPFILL_AB_MF_O3F row (own test, 100004744526554); GAPFILL_AB_CM4_O1 org + row (helper check, 100004743560476 / 100004744525524); GAPFILL_AB_CM4_O2F (fresh F v1.0.0, 100004744525588 / 100004743560516); GAPFILL_AB_CM4_O3R (R v1.0.1, 100004744527397 / 100004743560563)
notes: Cost Management batch 04 (sitting 2). Own try 1 on own plant GAPFILL_AB_MF1_O1 (no project tracking) refused FND_CMN_INVALID_ATTRB_API_SERV 'The value of the attribute Organization isn't valid', nothing created; try 2 on own project-tracked plant passed. New helper project_plant_row.py (verified live). F PASS but Step 1 used an undefined <NAME> and the helper picked a non-prefix template: v1.0.1 defines <NAME>, helper --prefix; R PASS. Compares PASS (own: defaults 0 -> 1, then 1 -> 2 (helper check); F: 2 -> 3; R: 3 -> 4; existing changed 0). no REST resource (projectAttributeDefaults HTTP 404); organizations read back by REST inventoryOrganizations. Minutes are batch shares.
