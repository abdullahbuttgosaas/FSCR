task_code: ORA_RCS_ASSOCIATE_EXPIRED_LOT_SUBINVLOC_WITH_INVENTORY_ORGANIZATIONS
task_name: Associate Expired Lot Subinventories and Locators with Inventory Organizations
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-06
minutes_to_write: 8
minutes_to_test: 12
waiting_minutes: 30
fresh_claude_pass: yes (F v1.0.0 PASS (100004743579980); R v1.0.1 PASS (100004744560484); R2 v1.0.2 PASS (100004744560795); R3 v1.0.3 PASS (100004743590207); R4 v1.0.4 PASS (100004743590286); R5 v1.0.5 PASS (100004744559698); last tester R5 on v1.0.5: no wrong sentence)
route: FSM CSV task-level import (ORA_RCS_EXPIRED_LOT_SUBINVLOC_FOR_INVENTORY_ORGANIZATIONS.csv), one row per own organization; read back by export compare + REST invOrgParameters ExpiredLotQuarantineSubinventory
depends_on: INV_MANAGE_SUBINVENTORIES_AND_LOCATORS (own organization without quarantine + own subinventory without locators)
test_records: own: GAPFILL_AB_IN6_O1 -> GFAB2 (100004743589389; FSCR stopped waiting, result fetched by ProcessId: OK; not imported twice); testers: F O2 -> GFAB5 (100004743579980); R O3 -> GFAB6 (new org + subinventory) (100004744560484); R2 O4 -> GFAB9 (new org + subinventory) (100004744560795); R3 O5 -> GFAB11 (new org + subinventory) (100004743590207); R4 O6 -> GFAB12 (new org + subinventory) (100004743590286); R5 O7 -> GFAB13 (new org + subinventory) (100004744559698). Own test organizations: GAPFILL_AB_IN6_O1 (100004743578429), O2 (100004743589467); made by testers through the subinventory skill: O3 (100004744558925), O4 (100004744561491), O5 (100004744559639), O6 (100004744562399), O7 (100004743591240).
notes: Inventory Management batch 12 (sitting 6, AB). Every load was for an own GAPFILL_AB_ organization; every tester: IMPORT RESULT OK and compare PASS (only prefix rows added, existing changed 0); Claude read back every tester record itself (offline export compare of the tester's before/after exports, plus REST where named). Wording gaps reported by testers were fixed and re-tested each round (CHANGELOG.md). Suggestions kept for a next version (not wrong): split the long Step 1 failure sentence into what you see and what to do; move the sentence on the new <SUB> code before 'Afterwards run the command above again'; repeat the invOrgParameters command in Step 4.
