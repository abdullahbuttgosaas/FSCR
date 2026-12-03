---
task_code: CST_MANAGE_ITEM_COST_PROFILE
---
# Manage Item Cost Profiles (CST_MANAGE_ITEM_COST_PROFILE): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.1. v1.0.1: Step 1 export before the grant check, one `<TODAY>` line, one name placeholder `<NAME>`, how to read all rows and pick values. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
An item cost profile tells Cost Management which cost profile (costing method, valuation structure) to use for one item in one cost organization and cost book. Without it Oracle uses the default cost profile. This skill adds ONE row for YOUR OWN new test item, so no real item changes how it is costed.

Use this skill to create a NEW item cost profile through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your own test item number: `<PREFIX>` plus a short upper-case suffix (Prerequisite 2) |
| `<CO_NAME>`, `<BOOK>`, `<MASTER>`, `<INV>` | cost organization name, one of its books, its item master organization, one of its inventory organizations (Prerequisite 1) |
| `<PROFILE>`, `<PROFILE_SET>` | an existing asset cost profile code and its set code (read them from the export in Step 1, rows of the same cost organization) |
| `<TODAY>` | today's date as `YYYY/MM/DD` (only where a row asks for it) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The FSCR export and import commands below already carry `--token-cache auto --no-open-browser`; `rest_read.py` adds them itself, and the other helpers work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. **A cost organization your signed-in account may use.** Cost rows that name a cost organization are refused unless the signed-in account has a Cost Accountant data grant on it (`CostOrganizationId isn't valid`, VERIFIED in Manage Overhead Cost Element Groups). Do the Step 1 export first (this check reads its zip), then list the account's grants (prints only role and cost organization names):
```bash
python3 "<GF_SCRIPTS>/cost_org_access.py" "<FSCR>" "<RUN>/export_before/"*.zip
```
Use one listed cost organization as `<CO_NAME>`. Its code `<CO_CODE>`, books and inventory organizations are in a read-only export of task `CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS` (same export command as Step 1 with that task code, folder `<RUN>/export_rel`):
```bash
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_rel/"*.zip --rows 20
```
`ORA_CST_ACCT_COST_ORG.csv` gives `CostOrgCode` (= `<CO_CODE>`), `CostOrgName` and `MasterOrganizationCode` (= `<MASTER>`); `CST_COST_ORG_BOOK.csv` gives the book (`CostBookCode` = `<BOOK>`); `ORA_CST_COST_ORG_INV.csv` gives its inventory organizations (`OrganizationCode` = `<INV>`). `Name` in `CST_COST_ORG_BOOK.csv` is the LEDGER name; the cost organization name is `CostOrgName` in `ORA_CST_ACCT_COST_ORG.csv`. Never grant a real person access to get one (only your own test users).
2. **Your own test item** `<NAME>` in `<MASTER>` and in `<INV>` (two REST POSTs, HTTP 201 VERIFIED). First check it does not exist: `python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" itemsV2 "q=ItemNumber='<NAME>'" --fields ItemNumber,OrganizationCode` (want `count 0`). Write `<RUN>/item_<ORG>.json` for `<ORG>` = `<MASTER>`, then `<INV>`:
```json
{"ItemNumber": "<NAME>", "OrganizationCode": "<ORG>", "ItemClass": "Root Item Class", "ItemDescription": "<NAME> test item",
 "PrimaryUOMValue": "Eaches", "ItemStatusValue": "Active", "LifecyclePhaseValue": "Production", "InventoryItemFlag": true,
 "CostingEnabledFlag": true, "InventoryAssetFlag": true, "UserItemTypeValue": "Purchased Item"}
```
POST each one (master first):
```bash
cd "<RUN>"; python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/itemsV2 --method POST --body-file item_<ORG>.json --header "Content-Type=application/vnd.oracle.adf.resourceitem+json" --no-open-browser --output item_<ORG>_out.json > item_<ORG>.log 2>&1; echo rc=$?; head -1 item_<ORG>.log
```
Want `rc=0` and `HTTP 201` both times; then the `itemsV2` read above gives `count 2`. Do NOT POST again after a time-out: read first.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_ITEM_COST_PROFILE --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `CST_ITEM_COST_PROFILE.csv` (one row per item, cost organization and book: 194 rows in our test; columns `Name, CostBookCode, ItemNumber, EffectiveStartDate, OrganizationCode, FromDate, ToDate, CostProfileCode, CostProfileCode1, CreationSourceCode, ...`).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "CST_ITEM_COST_PROFILE.csv": [
    {"Name": "<CO_NAME>", "CostBookCode": "<BOOK>", "ItemNumber": "<NAME>", "EffectiveStartDate": "<TODAY>",
     "OrganizationCode": "<MASTER>", "CostProfileCode": "<PROFILE>", "AssetCostProfileSetCode": "<PROFILE_SET>",
     "CreationSourceCode": "MANUAL"}
  ]
}
```
`CreationSourceCode` is required: without it the row is refused with `JBO-27014: Attribute CreationSourceCode ... is required` (VERIFIED); `MANUAL` is the value for a row you add (VERIFIED; `DEFAULT_COST_PROFILE` and `OVERRIDE` rows are made by Oracle). `OrganizationCode` is the item MASTER organization, as on the existing rows of the same cost organization (VERIFIED). To see every existing row (codes to copy, used values): `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 200` (`--grep` prints only rows holding your name). Take `<PROFILE>` and `<PROFILE_SET>` from an existing row of the same cost organization and book (`CostProfileCode`, `AssetCostProfileSetCode`).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len ItemNumber=40
```
It must print `wrote ... load.zip` with 1 row in `CST_ITEM_COST_PROFILE.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_ITEM_COST_PROFILE --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep prints nothing, the ProcessId is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`. `StatusCode: (unknown)` in FSCR's own output is normal. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4 (the record may already exist).

## Step 4: Read back
1. Export again (same command as Step 1, output folder `<RUN>/export_after`; again exactly one `*.zip`), then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `CST_ITEM_COST_PROFILE.csv` (ONE new row). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. There is no REST resource for this object (VERIFIED: GET returns HTTP 404 for the names tried: `itemCostProfiles`, `costProfiles`). The export compare in step 1 is the proof.

## Rules and limits
- Only for your own test item; a row for a real item changes how that item is costed from now on.
- The test item stays (no delete by CSV or REST); it has no stock and no transactions.
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own item `GAPFILL_AB_CM5_IT1` (REST, master + inventory organization of the cost organization the account has a grant on). Try 1 without `CreationSourceCode` refused (100004743560658, nothing created); try 2 ProcessId 100004744526714: rows 194 -> 195, existing changed 0.
