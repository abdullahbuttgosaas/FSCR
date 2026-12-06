task_code: ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES
task_name: Manage Inventory Document Output Preferences
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 6
fresh_claude_pass: yes (F v1.0.0 PASS (100004744557826); tester found no wrong sentence)
route: FSM CSV task-level import (ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_LINE.csv, header copied unchanged with --keep-parent; scripts/doc_pref_rows.py), one line for an own organization and subinventory; read back by export compare
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS and INV_MANAGE_SUBINVENTORIES_AND_LOCATORS (own organization with a subinventory)
test_records: own: GAPFILL_AB_IN6_O1 / GFAB1 under job InvMoPickSlipReport (100004744562473); tester F: GAPFILL_AB_IN6_O3 (100004744557826)
notes: Inventory Management batch 14 (sitting 7, AB). Own import: FSCR stopped waiting with a network time-out after the ProcessId; result fetched by ProcessId (OK, 2 objects), not imported twice. Export compare PASS: header 1 -> 1 changed 0, lines 3 -> 4. Claude read back the tester record (lines 4 -> 5, header changed 0, PASS). Tester suggestions not applied: name the printer value, simpler printer lookup.
