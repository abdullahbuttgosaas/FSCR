task_code: ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS
task_name: Manage Intersubinventory Parameters
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-06
minutes_to_write: 8
minutes_to_test: 12
waiting_minutes: 30
fresh_claude_pass: yes (F v1.0.0 PASS (100004744559017); R v1.0.1 PASS (100004744557086); R2 v1.0.2 PASS (100004744556884); R3 v1.0.3 PASS (100004744560830); R4 v1.0.4 PASS (100004743591026); last tester R4 on v1.0.4: no wrong sentence)
route: FSM CSV task-level import (ORA_INV_INTERSUB_PARAMETER.csv), one transfer pair of own subinventories; read back by export compare
depends_on: INV_MANAGE_SUBINVENTORIES_AND_LOCATORS (two own subinventories in an own organization)
test_records: own: GAPFILL_AB_IN6_O1 GFAB1 -> GFAB2 (100004743589048; try 1 100004743578508 refused: StartDate required); testers: F O1 GFAB2 -> GFAB1 (100004744559017); R O2 GFAB5 -> GFAB3F (100004744557086); R2 O1 GFAB1 -> GFAB7 (100004744556884); R3 O1 GFAB2 -> GFAB7 (100004744560830); R4 O1 GFAB7 -> GFAB1 (100004743591026). Own test organizations: GAPFILL_AB_IN6_O1 (100004743578429), O2 (100004743589467); made by testers through the subinventory skill: O3 (100004744558925), O4 (100004744561491), O5 (100004744559639), O6 (100004744562399), O7 (100004743591240).
notes: Inventory Management batch 11 (sitting 6, AB). Every load was for an own GAPFILL_AB_ organization; every tester: IMPORT RESULT OK and compare PASS (only prefix rows added, existing changed 0); Claude read back every tester record itself (offline export compare of the tester's before/after exports, plus REST where named). Wording gaps reported by testers were fixed and re-tested each round (CHANGELOG.md). Suggestions kept for a next version (not wrong): Step 1: split the long failure sentence into 'what you will see' and 'what to do'; Step 2: the bracket '(they may ask for a check)' can be dropped where no note asks for one; a grep line to spot HTTP 401/403 inside the .out files; one python3 style in all code blocks; the skill could say the column order of the export may differ from the list (names only); a tip to hide Submitted By when sharing the import log.
