task_code: ORA_MANAGE_SHIPPING_DOCUMENT_OUTPUT_PREFERENCES
task_name: Manage Shipping Document Output Preferences
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 2
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS (100004744557845); tester found no wrong sentence)
route: FSM CSV task-level import (ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_LINE.csv, header copied unchanged with --keep-parent; scripts/doc_pref_rows.py), one line for an own organization; read back by export compare
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (own test organization)
test_records: own: GAPFILL_AB_IN6_O1 under job WshPackingListBIPJob (100004744557758); tester F: GAPFILL_AB_IN6_O3 (100004744557845)
notes: Inventory Management batch 14 (sitting 7, AB). First try OK. Export compare PASS: headers 4 -> 4 changed 0, lines 3 -> 4. Claude read back the tester record (lines 4 -> 5, PASS). Tester suggestions not applied: printer value lookup; say that only the packing slip job has one open header (the helper's job list shows it).
