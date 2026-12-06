task_code: INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD
task_name: Manage Inventory Account Alias Key Flexfield
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 8
fresh_claude_pass: yes (F v1.0.0 PASS (100004744559792)); v1.0.1 adds only notes suggested by the tester (counts grow, compare code list, wait time), no re-test needed
route: FSM CSV task-level import (KEY_FLEXFIELD_STRUCTURE.csv + ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv, parent FND_APP_KEY_FLEXFIELD row MDSP copied unchanged); read back by REST keyFlexfields expand=structures and export compare; flexfield not deployed
depends_on: an own character value set (ORA_INV_MANAGE_INVENTORY_VALUE_SETS; GAPFILL_AB_IN6_VS1 used)
test_records: own: structure GAPFILL_AB_IN8_AKS1 + segment GAPFILL_AB_IN8_AKG1 on MDSP (100004744562571); tester F: GAPFILL_AB_IN8_AKS1F + GAPFILL_AB_IN8_AKG1F (100004744559792); all disabled
notes: Inventory Management batch 15 (sitting 8, AB). Judged safe: a NEW disabled structure with no structure instance is a new record nobody uses (the key flexfield already held user-made disabled structures); existing structures, segments and instances untouched; no deployment (status DEPLOYED before and after). Try 1 refused with FND-2567 (segment identifier GAPFILL_AB_IN8_AKG1 not valid: letters and digits only), whole package rolled back (100004744559775); try 2 with identifier GfabIn8Akg1 OK, 3 rows (100004744562571). REST DEPLOYED 4 with own structure disabled; export compare PASS (3 -> 4, existing changed 0). Claude read back the tester record by REST (DEPLOYED 5, its structure disabled; tester compare 4 -> 5 PASS). New helper scripts/log_messages.py (shows the FND message hidden in the flexfield load log).
