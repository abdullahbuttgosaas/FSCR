task_code: INV_MANAGE_SUBINVENTORIES_AND_LOCATORS
task_name: Manage Subinventories and Locators
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-06
minutes_to_write: 8
minutes_to_test: 12
waiting_minutes: 30
fresh_claude_pass: yes (F v1.0.0 PASS (100004744559003); R v1.0.1 PASS (100004744559063); R2 v1.0.2 PASS (100004744560453); R3 v1.0.3 PASS (100004744561519); EL-R2 v1.0.3 PASS (100004744557410); EL-R3 v1.0.4 PASS (100004744560968); EL-R4 v1.0.5 PASS (100004743591117); EL-R5 v1.0.6 PASS (100004744557636); last tester EL-R5 on v1.0.6: no wrong sentence)
route: FSM CSV task-level import (INV_INVENTORY_SUBINVENTORY.csv + translation); own organization by plant_row.py + INV_MANAGE_INVENTORY_ORGANIZATIONS CSV; read back by REST subinventories and export compare
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (own test organization)
test_records: own: GFAB1 + GFAB2 in GAPFILL_AB_IN6_O1 (100004743578466); GFAB5 in O2 for testers; testers: F GFAB3F in O2 (100004744559003); R GFAB7 in O1 (100004744559063); R2 GFAB8 in O1 (100004744560453); R3 GFAB10 in O2 (100004744561519); EL-R2 GFAB9 in O4, by the expired-lot tester (100004744557410); EL-R3 GFAB11 in O5, by the expired-lot tester (100004744560968); EL-R4 GFAB12 in O6, by the expired-lot tester (100004743591117); EL-R5 GFAB13 in O7, by the expired-lot tester (100004744557636). Own test organizations: GAPFILL_AB_IN6_O1 (100004743578429), O2 (100004743589467); made by testers through the subinventory skill: O3 (100004744558925), O4 (100004744561491), O5 (100004744559639), O6 (100004744562399), O7 (100004743591240).
notes: Inventory Management batch 11 (sitting 6, AB). Every load was for an own GAPFILL_AB_ organization; every tester: IMPORT RESULT OK and compare PASS (only prefix rows added, existing changed 0); Claude read back every tester record itself (offline export compare of the tester's before/after exports, plus REST where named). Wording gaps reported by testers were fixed and re-tested each round (CHANGELOG.md). Subinventory codes are at most 10 characters, so the code is GFAB<n> and the GAPFILL_AB_ name is in the description (naming decision of this sitting). A tester found that plant_row.py copied the template organization's expired-lot quarantine columns; the module copy of plant_row.py now leaves them out (checked offline) and the skill says so. Suggestions kept for a next version (not wrong): give the 18-character limit of <ORG> in the Placeholders; expected builder output for the organization package (ORA_INV_ORG_PARENT_FOR_INVORG.csv: 1 row(s)); say that plant_row.py also prints a candidates list (other organizations' codes); say the organization part is proven by the REST count only.
