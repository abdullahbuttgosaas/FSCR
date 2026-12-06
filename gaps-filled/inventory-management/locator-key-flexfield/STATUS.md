task_code: INV_MANAGE_INVENTORY_LOCATOR_KEY_FLEXFIELD
task_name: Manage Inventory Locator Key Flexfield
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 8
fresh_claude_pass: yes (F v1.0.0 PASS (100004743590794)); v1.0.1 adds only notes suggested by the tester (counts grow, compare code list, wait time), no re-test needed
route: FSM CSV task-level import (KEY_FLEXFIELD_STRUCTURE.csv + ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv, parent FND_APP_KEY_FLEXFIELD row MTLL copied unchanged); read back by REST keyFlexfields expand=structures and export compare; flexfield not deployed
depends_on: an own character value set (ORA_INV_MANAGE_INVENTORY_VALUE_SETS; GAPFILL_AB_IN6_VS1 used)
test_records: own: structure GAPFILL_AB_IN8_LKS1 + segment GAPFILL_AB_IN8_LKG1 on MTLL (100004744557930); tester F: GAPFILL_AB_IN8_LKS1F + GAPFILL_AB_IN8_LKG1F (100004743590794); all disabled
notes: Inventory Management batch 15 (sitting 8, AB). Judged safe: a NEW disabled structure with no structure instance is a new record nobody uses (the key flexfield already held user-made disabled structures); existing structures, segments and instances untouched; no deployment (status DEPLOYED before and after). Try 1 refused with FND-2567 (segment identifier GAPFILL_AB_IN8_LKG1 not valid: letters and digits only), whole package rolled back (100004744563040); try 2 with identifier GfabIn8Lkg1 OK, 3 rows (100004744557930). REST DEPLOYED 15 with own structure disabled; export compare PASS (14 -> 15, existing changed 0). Claude read back the tester record by REST (DEPLOYED 16, its structure disabled; tester compare 15 -> 16 PASS). New helper scripts/log_messages.py (shows the FND message hidden in the flexfield load log).
