task_code: CST_MANAGE_OVERHEAD_COST_ELEMENT_GROUPS
task_name: Manage Overhead Cost Element Groups
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 9
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 PASS with one wrong sentence; fixed in v1.0.1; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: CST_MANAGE_COST_ELEMENTS (own OVERHEAD cost element); a Cost Accountant data grant of the signed-in account on a cost organization (helper scripts/cost_org_access.py; ORA_CST_MANAGE_COST_ORG_DATA_ACCESS if none)
test_records: GAPFILL_AB_CM2_OG1 (cost organization with the account's grant, element GAPFILL_AB_CM1_CE1) (own test, 100004743560139); GAPFILL_AB_CM2_OG2F (element GAPFILL_AB_CM1_CE2F) (fresh F v1.0.0, 100004743560231); GAPFILL_AB_CM2_OG3R (element GAPFILL_AB_CM1_CE1) (R v1.0.1, 100004743560253)
notes: Cost Management batch 02 (sitting 1). own try 1 on a cost organization without a grant (ProcessId 100004744524864) refused FND_CMN_INVALID_ATTRB_API_SERV 'CostOrganizationId isn't valid' (nothing created); the account's dataSecurities show one Cost Accountant grant; try 2 on that cost organization passed. Fresh F PASS but found a wrong sentence: Prerequisite 2 said a new element can be checked in this task's own export (it lists only elements already in a group). Fixed in v1.0.1 (check in the cost elements export, with the command); R re-test PASS, no wrong sentence. Compares PASS (own: groups 18 -> 19, details 19 -> 20; fresh: 19 -> 20, 20 -> 21; R: 20 -> 21, 21 -> 22; existing changed 0). no REST resource (costElementGroups, overheadCostElementGroups HTTP 404). Minutes are batch shares.
