task_code: RCV_MANAGE_RECEIVING_PARAMETERS
task_name: Manage Receiving Parameters
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-06
minutes_to_write: 8
minutes_to_test: 12
waiting_minutes: 30
fresh_claude_pass: yes (F v1.0.0 PASS (100004743578734); R v1.0.1 PASS (100004744559509); R2 v1.0.2 PASS (100004744561687); R3 v1.0.3 PASS (100004744559671); last tester R3 on v1.0.3: no wrong sentence)
route: FSM CSV task-level import (RCV_OPTIONS.csv), one row for an own organization; read back by export compare
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (own test organization)
test_records: own: GAPFILL_AB_IN6_O1 (100004743579794); testers: F O2 (100004743578734); R O3 (100004744559509); R2 O4 (100004744561687); R3 O5 (100004744559671). Own test organizations: GAPFILL_AB_IN6_O1 (100004743578429), O2 (100004743589467); made by testers through the subinventory skill: O3 (100004744558925), O4 (100004744561491), O5 (100004744559639), O6 (100004744562399), O7 (100004743591240).
notes: Inventory Management batch 11 (sitting 6, AB). Every load was for an own GAPFILL_AB_ organization; every tester: IMPORT RESULT OK and compare PASS (only prefix rows added, existing changed 0); Claude read back every tester record itself (offline export compare of the tester's before/after exports, plus REST where named). Wording gaps reported by testers were fixed and re-tested each round (CHANGELOG.md). Suggestions kept for a next version (not wrong): Step 1: split the long failure sentence into 'what you will see' and 'what to do'; Step 2: the bracket '(they may ask for a check)' can be dropped where no note asks for one; a grep line to spot HTTP 401/403 inside the .out files; one python3 style in all code blocks.
