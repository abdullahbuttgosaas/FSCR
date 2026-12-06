task_code: ORA_INVENTORY_ATTRIBUTE_CONFIGURATION
task_name: Inventory Attribute Configurations
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 PASS (100004744557861)); v1.0.1 changes only labels and notes after the pass (GUESS -> VERIFIED, count note, REST reading tip; no re-test needed)
route: FSM CSV task-level import (ORA_INVENTORY_ATTRIBUTE_APPLICABILITIES.csv under one organization-specific header copied unchanged with --keep-parent ColumnName); read back by export compare and REST inventoryAttributeSetups (expand attributeApplicabilities)
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (own test organization); an existing ORA_SPECIFIC_ORGANIZATION attribute header
test_records: own: GAPFILL_AB_IN6_O1 under ITEM_EXPIRATION_DATE (100004743590500); tester F: GAPFILL_AB_IN6_O3 under ITEM_EXPIRATION_DATE (100004744557861)
notes: Inventory Management batch 14 (sitting 7, AB). Own test sent both organization-specific headers: Oracle keyed the header by ApplicabilityCode, skipped the second as duplicate key (warning) and attached the row to the first; export compare PASS (headers 5 -> 5 changed 0, applicabilities 0 -> 1); REST shows it. The skill sends only the chosen header; the fresh test confirmed it (no warning). Not a permanent slot: no new attribute header is created. Claude read back the tester record (export compare PASS).
