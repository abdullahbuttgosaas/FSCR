# Associate Source Organization with Inventory Organization (ORA_RCS_ASSOCIATE_SOURCE_ORGANIZATION_WITH_INVENTORY_ORGANIZATION): set the replenishment source of an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 12 (sitting 6, AB), 2026-12-06; fixed in batch 15 (sitting 8, AB), 2026-12-07. Version 1.1.1.
**Status: works (VERIFIED 2026-12-07)** once a shipping network from the source to `<ORG>` exists (Prerequisite 3). Without it Oracle refuses the source (see "History").

## What it is and when to use
An inventory organization can name a default replenishment source: another organization (`SourceType` 1) or one of its own subinventories (`SourceType` 2, GUESS from Oracle's organization parameters page). It is a field of the organization parameters (REST `inventoryOrganizations/<id>/child/invOrgParameters`: `SourceType`, `SourceOrganizationId`, `SourceOrganizationCode`, `SourceOrganizationName`, `SourceSubinventory`, VERIFIED). The task's CSV sets it per organization. Use this skill only for YOUR OWN test organization.
Route: FSM CSV (VERIFIED). Read-back: REST `invOrgParameters` of `<ORG>` and the export compare (VERIFIED).

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` |
| `<ORG>` | YOUR OWN test inventory organization (destination), containing `<PREFIX>` |
| `<SRC>` | the source organization's CODE: another of YOUR OWN test organizations |
| `<SRC_NAME>` | the source organization's NAME (the CSV column is `SourceOrganizationName`; read it in Prerequisite 1; for organizations made by the subinventory skill the name equals the code, VERIFIED) |

Windows (Git Bash): `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, paths `E:/...`, `python` for `python3`.

## Sign-in
`cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto` (a person completes the browser page; skip if a sign-in is cached). Never print user names, tokens or server addresses.

## Prerequisites
1. Two of your own test organizations: `<ORG>` (gets the source) and `<SRC>`. Check them and read `<ORG>`'s id and `<SRC>`'s name:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<SRC>'" --fields OrganizationCode,OrganizationName
```
Each must print `count 1`. If one is missing, create it with Prerequisite 1 of `../subinventories-and-locators/SKILL.md`. Both should be in the same business unit (VERIFIED with two organizations made from the same template; a source from another business unit and item master was refused, but that was also without a network).
2. `<ORG>` has no source yet:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" "inventoryOrganizations/<OrganizationId>/child/invOrgParameters" --fields SourceType,SourceOrganizationCode,SourceSubinventory
```
Want all `None` (VERIFIED for a new organization). If a source is set, pick another `<ORG>` (a load would change it).
3. **A shipping network from `<SRC>` to `<ORG>` (the key prerequisite, VERIFIED).** Without it Oracle refuses the row with `The value of the attribute SourceOrganizationId isn't valid.` (VERIFIED 3 times, 2026-12-06); with it the same row loads (VERIFIED 2026-12-07). Check it with a read-only export of the task `INV_MANAGE_INTERORGANIZATION_PARAMETERS`:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_INTERORGANIZATION_PARAMETERS --data   --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/network_export" --token-cache auto --no-open-browser > "<RUN>/network_export.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/network_export/"*.zip --grep <ORG>
```
You need a `row:` line with `'FromOrganizationCodeRef': '<SRC>'` and `'ToOrganizationCodeRef': '<ORG>'`. If there is none, create that network with `../interorganization-parameters/SKILL.md` (`<FROM_ORG>` = `<SRC>`, `<TO_ORG>` = `<ORG>`), then go on.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_SOURCE_ORGANIZATION_WITH_INVENTORY_ORGANIZATION --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
Expected (VERIFIED): one file `ORA_RCS_SOURCE_ORGANIZATION.csv` (columns `OrganizationCode`, `SourceType`, `SourceSubinventory`, `SourceOrganizationName`, `ClassificationCode`, `EffectiveStartDate`; 5 rows on the tested environment before our load, more after it: only organizations that have a source). No `row:` line may show `<ORG>`.

## Step 2: Build the row
`<RUN>/rows.json`:
```json
{"ORA_RCS_SOURCE_ORGANIZATION.csv": [{"OrganizationCode": "<ORG>", "SourceType": "1", "SourceOrganizationName": "<SRC_NAME>",
  "ClassificationCode": "INV", "EffectiveStartDate": "0001/01/01"}]}
```
(`ClassificationCode` INV and `EffectiveStartDate` 0001/01/01 as in every working row, VERIFIED.)
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected: `wrote ... | ORA_RCS_SOURCE_ORGANIZATION.csv: 1 row(s)  | other CSVs header only` (VERIFIED).

## Step 3: Import
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_SOURCE_ORGANIZATION_WITH_INVENTORY_ORGANIZATION \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
Keep the number after `process:` (the **ProcessId**). Success (VERIFIED): `A total of 1 rows were processed. 0 rows of them failed` and `IMPORT RESULT: OK (0 failed objects)`. Without the network of Prerequisite 3 (VERIFIED): `Completed with errors`, message `FND_CMN_INVALID_ATTRB_API_SERV: The value of the attribute SourceOrganizationId isn't valid.`; nothing is created. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4.

## Step 4: Read back
1. REST: Prerequisite 2's read again: want `SourceType` `1` and `SourceOrganizationCode` `<SRC>` (VERIFIED).
2. Export again (the Step 1 export with `export_after` in place of `export_before`, in the folder and the `.out` file) and compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `RESULT: PASS (only prefix rows added, existing changed 0)` with your `<ORG>` row added to `ORA_RCS_SOURCE_ORGANIZATION.csv` (VERIFIED).

## Rules and limits
- Only your own organization; a source on a real organization changes its replenishment.
- New records only; never edit or delete an existing record. Never import the full export.
- Never print or save sign-in values, tokens, server addresses or user names.

## History and worked example (VERIFIED; do not reuse the codes)
| Try | Date | Route | Destination / source | Result |
|---|---|---|---|---|
| 1 | 2026-12-06 | CSV | `GAPFILL_AB_IN6_O1` <- `Test Inv Org N01` (other master and unit, no network) | refused SourceOrganizationId isn't valid (ProcessId 100004743578600) |
| 2 | 2026-12-06 | CSV | `GAPFILL_AB_IN6_O2` <- `GAPFILL_AB_IN6_O1` (same unit, no network) | refused, same message (ProcessId 100004744556262) |
| 3 | 2026-12-06 | REST PATCH `invOrgParameters` of O2 | `SourceType` 1, `SourceOrganizationId` = id of O1 | HTTP 400, same message |
| 4 | 2026-12-07 | CSV | `GAPFILL_AB_IN6_O2` <- `GAPFILL_AB_IN6_O1`, after the shipping network O1 -> O2 was created (task `INV_MANAGE_INTERORGANIZATION_PARAMETERS`) | OK, 1 row (ProcessId 100004744563078); REST `SourceType` 1, `SourceOrganizationCode` `GAPFILL_AB_IN6_O1`; export compare PASS (5 -> 6) |
The only change between try 2 and try 4 was the shipping network: it is the cause.
