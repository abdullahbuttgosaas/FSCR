task_code: ORA_RCS_ASSOCIATE_SUPPLIER_W_MFG_ORG
task_name: Associate Supplier with Contract Manufacturing Plant
module: Manufacturing
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 6
minutes_to_test: 14
waiting_minutes: 6
fresh_claude_pass: yes (F v1.0.0 FAIL with proven cause, fixed; R v1.0.1 PASS with no wrong sentence)
route: REST inventoryOrganizations child invOrgParameters PATCH (ContractManufacturingFlag + SupplierId + SupplierSiteId) on an own new plant; the task FSM CSV (ORA_RCS_CONTRACT_MFG_ORG) reads it back and round-trips it (it only updates plants that are already contract plants)
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (own new manufacturing plant without project tracking, FSM CSV, helper plant_row.py); a spend-authorized supplier with an unused active purchasing site (ORA_RCS_MANAGE_SUPPLIER; existing test supplier used because site creation needs procurement-agent rights)
test_records: plants GAPFILL_AB_MF1_O1 (own, plain plant, 100004743559510), GAPFILL_AB_MF1_O2 (own, contract plant linked to GS-TEST-SUPPLIER / site 1, 100004744521476), GAPFILL_AB_MF_O3F (fresh F, project-tracked, not flagged, 100004744521523), GAPFILL_AB_MF_O4R (R, contract plant linked to ERPTEST Site Supplier ZZ / ERPTEST-SITE, 100004744521594); task CSV tries 100004744524521, 100004744519752, 100004744519761 (refused, nothing changed), round trip 100004744525006 (PASS)
notes: Manufacturing batch 01 (sitting 1). No organization was ours, so own new plants were made by the inventory organization CSV (REST create had been refused in Maintenance). Task CSV: 3 refused tries (no site: 'Contract mfg Flag required data is not available'; duplicate site name: empty message; unique site: FND_CMN_RCRD_VAL, the CSV inserts the organization). Proven cause: the CSV only updates existing contract plants; the first link is REST invOrgParameters PATCH. ContractMfgFlag Y in the inventory organization CSV is ignored; a parent-level PATCH answers 200 and changes nothing. Fresh F failed: its template plant had project tracking (RCS-3360261); plant_row.py now skips such templates and the skill checks TrackByProjectFlag. Plants cannot be deleted: O1 and O3F stay as unused plain plants.
