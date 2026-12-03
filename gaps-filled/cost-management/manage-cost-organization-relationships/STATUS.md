task_code: CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS
task_name: Manage Cost Organization Relationships
module: Cost Management
status: failed
filled_by: AB
date: 2026-12-03
minutes_to_write: 4
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: no (not run: no working load to test)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: CST_MANAGE_COST_ORGANIZATIONS, CST_MANAGE_COST_BOOKS, an own inventory organization in an own profit center business unit
test_records: none created (3 tries: 100004744527530 refused, 100004743561172 refused, 100004744525859 OK but 0 rows added)
notes: Cost Management batch 05 (sitting 3). FAILED after 3 tries, each after a written diagnosis. Try 1 (own cost organization GAPFILL_AB_CM4_CO1 + own book GAPFILL_AB_CM2_BK1 + own project-tracked organization GAPFILL_AB_CM4_O1, dates 0001/01/01): CST_ORG_FROM_DATE_E 'The from date must be between the cost organization's start and end dates'. Diagnosis: the cost organization starts 2026-12-01 (REST costOrganizations). Try 2 (dates 2026/12/01): CST-2385837 the inventory organization can't be associated with the cost organization (must be active and in a profit center business unit); the own organization is a copy of a real one and keeps the real business unit. Try 3 (no inventory organization row): IMPORT RESULT OK, only the set assignment detail ran, compare 0 rows added: a book is not taken without an inventory organization (GUESS). Compares after try 1 and try 3: existing changed 0. Cause: no own inventory organization in an own profit center business unit of the cost organization's legal entity. Next step: make an own business unit with the costing and materials functions on the own legal entity, an own inventory organization in it, then the load; or try REST costOrganizationRelationships (GET HTTP 200, write not tried). Adding a book or organization to a real cost organization is unsafe (changes how its transactions are costed). Minutes are batch shares.
