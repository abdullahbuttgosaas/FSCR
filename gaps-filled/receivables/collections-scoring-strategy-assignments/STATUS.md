task_code: ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS
task_name: Manage Collections Scoring and Strategy Assignments
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 10
minutes_to_test: 9
waiting_minutes: 16
fresh_claude_pass: yes (F passed first try; a note on where to read the business unit was added after, no re-test needed)
route: FSM CSV task import (ORA_IEX_STRATEGY_ASSIGNMENT_MATRIX.csv, one new disabled row)
depends_on: ORA_IEX_MANAGE_COLLECTIONS_SCORING (a score), ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES (a strategy group), AR_MANAGE_CUSTOMER_PROFILE_CLASSES (a profile class), a business unit; existing seeded ones referenced, not changed
test_records: GAPFILL_AB_AR9_SA3, GAPFILL_AB_AR9_SA4F (EnabledFlag N); tries SA1 and SA2 refused, nothing created
notes: Column Name = business unit, Name1 = profile class (both required for a new row: FND_CMN_REQ_ATTRIB_API_SERV3; seeded rows leave them empty). Tries 1 and 2 refused and proved empty by export; try 3 PASS. ProcessIds 100004743594650 (refused), 100004744562854 (refused), 100004743594760 (own PASS), 100004744562901 (fresh F).
