# Associate Supplier with Contract Manufacturing Plant (ORA_RCS_ASSOCIATE_SUPPLIER_W_MFG_ORG): make an own test plant a contract manufacturing plant linked to a supplier site

Added by GoSaaS, not part of official FSCR. Gap fill, Manufacturing module, 2026-12-03. Version 1.0.1.
Labels: **VERIFIED** = seen live (2026-12-03) · **GUESS** = not run live.

## What it is and when to use
A contract manufacturing plant is an inventory organization that is a manufacturing plant, flagged "contract manufacturing", and linked to the supplier and supplier site that does the work. This task sets that link. Every existing organization belongs to someone else's setup, so this skill first creates its OWN new test plant, then flags it and links it. It never changes an existing organization.

Routes (all VERIFIED on our environment):
- **First link of a plant: REST** `inventoryOrganizations/<OrgId>/child/invOrgParameters/<OrgId>` PATCH with `ContractManufacturingFlag`, `SupplierId`, `SupplierSiteId`.
- **The task's FSM CSV** (`ORA_RCS_CONTRACT_MFG_ORG.csv`: `OrganizationCode, MfgPlantFlag, ContractMfgFlag, SupplierName, SupplierSiteName`) only works for a plant that is **already** a contract manufacturing plant (the export lists only those). For any other plant the import tries to insert the organization again and is refused `FND_CMN_RCRD_VAL: A record with the value <ORG> already exists`. A row without a site is refused `Contract mfg Flag required data is not available ... Skipping the org`. A row that re-sends the current values of a contract plant passes and changes nothing (round trip). Use the CSV to read (export) and to change the supplier or site of an existing contract plant (GUESS for a real change: only the unchanged round trip was run).
- Not working (VERIFIED): `ContractMfgFlag=Y` in the inventory organization CSV is ignored at creation; a PATCH of `ContractManufacturingFlag` alone on the parent `inventoryOrganizations` item answers HTTP 200 and changes nothing.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GFS>` | the folder `gaps-filled/manufacturing/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<ORG>` | your new plant code: `<PREFIX>` + a short upper-case suffix, **at most 18 characters** (17 VERIFIED; 18 GUESS) |
| `<SID>`, `<SSID>` | the supplier id and supplier site id, read live (Prerequisite 1) |
| `<OID>` | your new plant's OrganizationId, read live (Step 2) |

Use absolute paths. Git Bash: `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` first, paths as `E:/...`; Windows: `python` for `python3`. Shell variables do not survive between tool calls.

## Sign-in
FSCR's own sign-in (a person completes the browser page; never type or print user names, passwords, tokens or server addresses): `cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`. Skip if a sign-in is cached. A sign-in lasts about an hour; on HTTP 401/403 or a hang, sign in again (or stop and report "SIGN-IN NEEDED").
Privacy: FSCR file names start with the environment name and logs name the submitting user: quote only codes, counts and ProcessIds.

## Prerequisites (numbered; do them in order)
1. **A spend-authorized supplier with one active purchasing site whose site name is unique for that supplier.** Best: your own supplier from the gap skill `manufacturing/manage-ic-cm-suppliers` with its optional site step (needs procurement-agent rights in a business unit; GUESS). If you cannot create a site (`POZ-2130514`, VERIFIED on our environment), use an existing **test** supplier's site: linking your own plant to it does not change the supplier. Find one (print only these fields):
```bash
python3 "<GFS>/rest_read.py" "<FSCR>" suppliers "q=Supplier LIKE '%TEST%';BusinessRelationshipCode='SPEND_AUTHORIZED'" limit=20 --fields Supplier,SupplierId
python3 "<GFS>/rest_read.py" "<FSCR>" "suppliers/<SID>/child/sites" --fields SupplierSite,SupplierSiteId,ProcurementBU,SitePurposePurchasingFlag,InactiveDate
```
Pick a supplier whose sites list shows exactly one site with that name, purchasing flag True and `InactiveDate` None, and whose site is **not already used by a contract plant** (look at the `SupplierSiteName` column of the task export, Step 1; GUESS that a used site is refused: a used site gave `RCS-3360070` once, but that plant also had project tracking on). Note `<SID>`, `<SSID>`, the supplier name and the site name. (VERIFIED: a supplier whose site name existed twice, once inactive, was refused in the CSV with an empty message; a unique active site passed.) Never use a real company's name in a test you write about.
2. **Your own new manufacturing plant** (task `INV_MANAGE_INVENTORY_ORGANIZATIONS`, FSM CSV; REST create of organizations was refused on our environment):
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_INVENTORY_ORGANIZATIONS --data \
  --wait-seconds 600 --poll-interval 15 --output-dir "<RUN>/org_export" --token-cache auto --no-open-browser > "<RUN>/org_export.out" 2>&1
python3 "<GFS>/plant_row.py" "<RUN>/org_export/"*.zip <ORG> "<RUN>/org_rows.json"
python3 "<GFS>/build_fsm_package.py" --export "<RUN>/org_export/"*.zip --rows "<RUN>/org_rows.json" --prefix <PREFIX> --out "<RUN>/org_load.zip"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code INV_MANAGE_INVENTORY_ORGANIZATIONS \
  --zip-file "<RUN>/org_load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/org_import" --token-cache auto --no-open-browser > "<RUN>/org_import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/org_import.out" | head -1
python3 "<GFS>/check_import_log.py" "<RUN>/org_import/"*process_log.txt
python3 "<GFS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode,ManufacturingPlantFlag,ContractManufacturingFlag
```
`plant_row.py` copies a self-master manufacturing plant row of the export **without project tracking** (plants with `ProjectReferenceEnabled 1` are skipped: Oracle refuses to make a project-tracked plant a contract plant, `RCS-3360261`, VERIFIED) and changes only code, name, master and item definition organization, Kanban prefix, maintenance N, contract N. It prints `template <code> | candidates [...] | new <ORG> | wrote <file>` (organization codes only). `build_fsm_package.py` must then print `wrote ... 1 row(s)`; the import `IMPORT RESULT: OK (0 failed objects)` (4 objects; your 1 row is counted under the business object "Inventory Organization"); REST `count 1`, `ManufacturingPlantFlag True`, `ContractManufacturingFlag False`. Then check project tracking is off:
```bash
python3 "<GFS>/rest_read.py" "<FSCR>" "inventoryOrganizations/<OID>/child/invOrgParameters" --fields OrganizationId,TrackByProjectFlag
```
Want `OrganizationId` = `<OID>` and `TrackByProjectFlag False`; if True, stop: this plant cannot become a contract plant (make another plant with `--template <another candidate>`). Note `OrganizationId` = `<OID>` and the ProcessId. If the import refuses the row, run `plant_row.py` again with `--template <another candidate>` into a new rows file (VERIFIED template: SEAMFG101 on our environment; a project-tracked template, now skipped by the script, made a plant that could not be flagged). An organization cannot be deleted: it stays as an unused test plant.

## Step 1: Read-only export of the task (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_SUPPLIER_W_MFG_ORG --data \
  --wait-seconds 600 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GFS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
Exactly one `*.zip`. Package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and `ORA_RCS_CONTRACT_MFG_ORG.csv` (contract plants only: it lists the contract plants that exist, 0 before our first test and 1 after it). Want no `row:` line for `<ORG>`.

## Step 2: Flag and link your plant (REST PATCH, your own plant only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; H="<GFS>/rest_call.py"; API=/fscmRestApi/resources/11.13.18.05
cd "<RUN>"
python3 "<GFS>/rest_read.py" "<FSCR>" "inventoryOrganizations/<OID>/child/invOrgParameters" --fields OrganizationId,ContractManufacturingFlag,SupplierId,SupplierSiteId
python3 -I -c "import json,sys; json.dump({'ContractManufacturingFlag':True,'SupplierId':int(sys.argv[2]),'SupplierSiteId':int(sys.argv[3])}, open(sys.argv[1],'w'))" "<RUN>/patch.json" <SID> <SSID>
python3 -B "$H" "<FSCR>" "$API/inventoryOrganizations/<OID>/child/invOrgParameters/<OID>" --method PATCH --body-file "<RUN>/patch.json" \
  --header "Content-Type=application/vnd.oracle.adf.resourceitem+json" --no-open-browser --output "<RUN>/patch_out.json" > patch.out 2>&1; echo "rc=$?"; head -1 patch.out
```
First read: `OrganizationId` = `<OID>` (the child always shows `OrganizationCode` None, VERIFIED; `<OID>` must be the id you read for `<ORG>` in Prerequisite 2: never PATCH another organization), `ContractManufacturingFlag` False, ids None. Fields to ask for in that read: `OrganizationId,ContractManufacturingFlag,SupplierId,SupplierSiteId`. PATCH success (VERIFIED): `rc=0`, `HTTP 200`. The answer may show `SupplierName` None; the read-back fills it.
Known refusals (nothing changes; at most 3 tries in all, one change per try):
| Message | Cause |
|---|---|
| `RCS-3360261` You can't enable tracking inventory by project and define the same plant as a contract manufacturer | the plant has project tracking on (VERIFIED): make another plant without it |
| `RCS-3360070` ... you must enter the Supplier and Supplier site attributes | seen with both ids sent, on a project-tracked plant and a site another contract plant already uses (cause not proven, GUESS): use an unused site |

## Step 3: Read back
1. REST:
```bash
python3 "<GFS>/rest_read.py" "<FSCR>" "inventoryOrganizations/<OID>/child/invOrgParameters" --fields ContractManufacturingFlag,SupplierName,SupplierSiteName
python3 "<GFS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationCode,ManufacturingPlantFlag,ContractManufacturingFlag
```
Want (VERIFIED): `ContractManufacturingFlag True` with your supplier and site names; the organization `ManufacturingPlantFlag True`, `ContractManufacturingFlag True`.
2. The task's own export: Step 1 again into `<RUN>/export_after`, then
```bash
python3 "<GFS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `RESULT: PASS (only prefix rows added, existing changed 0)` **and** `ORA_RCS_CONTRACT_MFG_ORG.csv ... rows added 1 ['<ORG>']` (PASS alone only proves nothing else changed; `added 0` means your link did not happen) (the row reads `<ORG>, Y, Y, <supplier>, <site>`, VERIFIED). Other prefix plants made after your before-export may also show as added.

## Rules and limits
- Only your own new plant. Never PATCH or import a row for an organization you did not create in this run: making someone's plant a contract plant changes how their work orders and purchasing behave, and Oracle may not let it be undone (GUESS).
- Organization codes: 17 characters VERIFIED; 18 is the GUESS limit (`plant_row.py` stops above 18).
- Never import twice after a dropped connection: wait 2 minutes and read back first.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the message from `check_import_log.py`, change one thing, confirm with a read before the next try (at most 3 tries).

## Worked example (VERIFIED, 2026-12-03; do not reuse the names)
| Step | Record | Result |
|---|---|---|
| own plant 1 | `GAPFILL_AB_MF1_O1` by inventory organization CSV, ProcessId 100004743559510 | created, manufacturing plant, not contract |
| task CSV try 1 | O1 + own supplier, no site, ProcessId 100004744524521 | refused "Contract mfg Flag required data is not available" |
| task CSV try 2 | O1 + supplier whose site name exists twice, ProcessId 100004744519752 | refused, empty message |
| task CSV try 3 | O1 + supplier with a unique active site, ProcessId 100004744519761 | refused `FND_CMN_RCRD_VAL` (the CSV inserts the organization) |
| own plant 2 | `GAPFILL_AB_MF1_O2` with `ContractMfgFlag Y` in the CSV, ProcessId 100004744521476 | created; contract flag ignored |
| parent PATCH | `ContractManufacturingFlag` only | HTTP 200, no change |
| child PATCH | O2 `invOrgParameters`: flag + SupplierId + SupplierSiteId | HTTP 200; REST and task export show O2 as contract plant with supplier and site (export 0 -> 1 row) |
| CSV round trip | O2 row unchanged, ProcessId 100004744525006 | PASS, changed 0 |
| fresh test F (v1.0.0) | `GAPFILL_AB_MF_O3F` from a project-tracked template, ProcessId 100004744521523 | plant created; PATCH refused `RCS-3360070`, then `RCS-3360261`; led to v1.0.1 |
