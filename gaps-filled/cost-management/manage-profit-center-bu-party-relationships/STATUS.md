task_code: ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP
task_name: Manage Profit Center Business Unit Party Relationship
module: Cost Management
status: open
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 2
waiting_minutes: 2
fresh_claude_pass: no (not run: no working load to test)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: an own profit center business unit, an own supplier (GAPFILL_AB_MF1_SUP1 exists), an own customer
test_records: none created (try 1 100004744526727 refused)
notes: Cost Management batch 05 (sitting 3). OPEN, cause known: try 1 (own business unit GAPFILL_AB_B15_BU3 + own supplier GAPFILL_AB_MF1_SUP1) refused JBO-27014 'Attribute ProfitCenterBuId ... is required': the own business unit is not in the profit center list. Every file of the task has 0 rows; a row for a real business unit would set its intercompany customer and supplier for every flow and cannot be removed by CSV, so only an own profit center business unit is safe. Next step: own business unit with business functions (GUESS Materials Management / Customer Contract Management) on an own legal entity, then try 2. Compare after try 1: 0 rows added, existing changed 0. Minutes are batch shares.
