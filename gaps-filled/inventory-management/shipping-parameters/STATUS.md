task_code: WSH_MANAGE_SHIPPING_PARAMETERS
task_name: Manage Shipping Parameters
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-06
minutes_to_write: 8
minutes_to_test: 12
waiting_minutes: 30
fresh_claude_pass: yes (F v1.0.0 PASS (100004743579989); R v1.0.1 PASS (100004744559488); R2 v1.0.2 PASS (100004744559595); R3 v1.0.3 PASS (100004744561962); R4 v1.0.4 PASS (100004743591409); last tester R4 on v1.0.4: no wrong sentence)
route: FSM CSV task-level import (WSH_SHIPPING_PARAMETER.csv), one row for an own organization, staging subinventory own; read back by export compare
depends_on: INV_MANAGE_SUBINVENTORIES_AND_LOCATORS (own organization with one own subinventory)
test_records: own: GAPFILL_AB_IN6_O1 (100004744556253; tries 100004744550877, 100004743578549, 100004743589150 refused: WeightUomClass, PickSequenceRuleId, GroupByFobFlag required; then column compare with working row M000); testers: F O2, GFAB5 (100004743579989); R O3, GFAB6 (100004744559488); R2 O4, GFAB9 (100004744559595); R3 O5, GFAB11 (100004744561962); R4 O6, GFAB12 (100004743591409). Own test organizations: GAPFILL_AB_IN6_O1 (100004743578429), O2 (100004743589467); made by testers through the subinventory skill: O3 (100004744558925), O4 (100004744561491), O5 (100004744559639), O6 (100004744562399), O7 (100004743591240).
notes: Inventory Management batch 11 (sitting 6, AB). Every load was for an own GAPFILL_AB_ organization; every tester: IMPORT RESULT OK and compare PASS (only prefix rows added, existing changed 0); Claude read back every tester record itself (offline export compare of the tester's before/after exports, plus REST where named). Wording gaps reported by testers were fixed and re-tested each round (CHANGELOG.md). Suggestions kept for a next version (not wrong): say that a row line follows `count 1 hasMore False`; move 'Step 1 then checks that <ORG> has no shipping parameters yet' out of Prerequisite 2 (it applies to every run); the dated example counts (about 10 rows, 8 and 5 of 12) have grown (15 rows, 11 and 8), as the skill says they will; a sed line to hide Submitted By; filter the long inspect_export.py output.
