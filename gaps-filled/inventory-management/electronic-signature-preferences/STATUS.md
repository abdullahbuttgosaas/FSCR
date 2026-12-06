task_code: ORA_EDR_ELECTRONIC_SIGN_PREF
task_name: Configure Electronic Signature Preferences
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 PASS (100004744557735); tester found no wrong sentence)
route: FSM CSV task-level import (ORA_EDR_SIGNATURE_ORGANIZATION.csv + 45 rows of ORA_EDR_SIGNATURE_TRANSACTION.csv, built by scripts/esign_rows.py), all signatures and e-records OFF; read back by export compare and REST electronicSignaturePreferences
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (own test organization)
test_records: own: GAPFILL_AB_IN6_O1 (try 1 100004744559718 and try 2 100004743591527 refused, nothing created; try 3 100004744557705 OK); tester F: GAPFILL_AB_IN6_O3 (100004744557735)
notes: Inventory Management batch 13 (sitting 7, AB). Tries 1 and 2 refused with JBO-26040 / ORA-01400 cannot insert NULL (export unchanged after try 1); cause proven by try 3: the transaction rows need ObjectVersionNumber 1 (built with --audit-from-metadata). Export compare PASS: organizations +1, transactions +45, existing changed 0; REST count 1. Claude read back the tester record (REST O3 count 1). Tester suggestions only (REST prints a dict line too; python vs python3).
