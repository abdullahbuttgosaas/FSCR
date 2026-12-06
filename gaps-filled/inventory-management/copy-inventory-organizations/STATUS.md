task_code: ORA_RCS_COPY_INVENTORY_ORGANIZATIONS
task_name: Copy Inventory Organizations
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (F v1.0.0 PASS (100004744559822); R v1.0.1 PASS (100004743590840), no wrong sentence)
route: FSM CSV task-level import (ORA_INV_ORG_PARENT_FOR_INVORG.csv, one row copied from an own organization by plant_row.py); read back by REST inventoryOrganizations and export compare
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (an own self-master test organization as template)
test_records: own: GAPFILL_AB_IN8_C1 from GAPFILL_AB_IN6_O1 (100004744557943); tester F: GAPFILL_AB_IN8_C1F from O3 (100004744559822); tester R: GAPFILL_AB_IN8_C1R from O5 (100004743590840)
notes: Inventory Management batch 15 (sitting 8, AB). Judged safe: a new organization with a GAPFILL_AB_ code copied from an own organization is a new record nobody uses. First try OK. REST: own master, same business unit as the template. Export compare PASS (ORA_INV_ORG_PARENT_FOR_INVORG.csv 37 -> 38, existing changed 0). Subinventories are not copied by this CSV route (template 4, copy 0). Tester F found that Step 4 did not explain the code list (<NEW>- is the Kanban card prefix; rows added counts changed own rows too) and the after-export retry; Claude also corrected the sentence on what plant_row.py changes (it also sets the Kanban prefix and 3 flags): v1.0.1, re-test R PASS with no wrong sentence. Claude read back C1F and C1R by REST.
