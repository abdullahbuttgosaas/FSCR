# Manage Maintenance Resource Instances (ORA_MNT_MAINT_RES_INSTANCES): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.1. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A resource instance is one real unit of a resource: a named machine for an EQUIPMENT resource (optionally linked to an asset) or a named person for a LABOR resource. This skill creates a new equipment instance of an equipment resource you created yourself, with no work center and no asset, so nothing existing points to it. (A labor instance needs a real person's party number; it is not used here.)

Use this skill to create a NEW equipment resource instance (of your own equipment resource) through the setup task's FSM CSV import (task-level export, then a task-level
import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare and REST `productionResources` (`ResourceInstancesCount` of your resource). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/maintenance/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new record's code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters |
| `<ORG>` | the code of a maintenance-enabled inventory organization, read live in Prerequisite 1 |
| `<RES>` | the code of YOUR OWN EQUIPMENT resource in `<ORG>` (Prerequisite 2) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser with their own Oracle account; never type or print user
names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The FSCR export and import commands below already carry
`--token-cache auto --no-open-browser`; `rest_read.py` adds them itself, and the other helpers work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report
"SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user.
Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. Pick a maintenance-enabled organization (read live; never copy a code from another environment):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=MaintenanceEnabledFlag=true" limit=200 \
  --fields OrganizationCode,OrganizationName,ManufacturingPlantFlag,Status
```
Use one with `Status` Active; if the person did not name one, take the first one in the list with
`ManufacturingPlantFlag` False (a pure maintenance organization; its name may still say "Manufacturing"). That code is `<ORG>`. VERIFIED (the list had 23 organizations, several pure
maintenance ones).
2. Have your own EQUIPMENT resource in `<ORG>`: run the gap skill `gaps-filled/maintenance/manage-maintenance-resources`
   (task Manage Maintenance Resources) with a NEW `<PREFIX>` code of your own and `ResourceType` EQUIPMENT (a code
   you created and noted yourself; a code that merely starts with `<PREFIX>` may be another tester's). Check it and note its instance count:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" productionResources "q=ResourceCode='<RES>'" \
  --fields OrganizationCode,ResourceCode,ResourceType,ResourceInstancesCount
```
   `count 1`, your `<ORG>`, `ResourceType` EQUIPMENT. Never add an instance to another person's resource. VERIFIED.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_MNT_MAINT_RES_INSTANCES --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new
folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `ORA_EQUIPMENT_RESOURCE_INSTANCE.csv`, `ORA_LABOR_RESOURCE_INSTANCE.csv` (all organizations).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for
rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines
with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another
`<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` (Steps 2 and 4, `rest_read.py`) take absolute paths and run from any folder;
only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "ORA_EQUIPMENT_RESOURCE_INSTANCE.csv": [
    {"EquipmentInstanceCode": "<NAME>", "OrganizationCode": "<ORG>", "EquipmentInstanceName": "<NAME> test instance",
     "ResourceCode": "<RES>"}
  ]
}
```
`WorkCenterCode`, `AssetNumber` and `InactiveDate` stay empty (VERIFIED: the instance loads without them). The labor file stays empty.

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops
when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len EquipmentInstanceCode=30
```
It must print `wrote ... load.zip` with 1 row in each file you filled and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_MNT_MAINT_RES_INSTANCES --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep
prints nothing, the ProcessId is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`.
`StatusCode: (unknown)` in FSCR's own output is normal. If the connection drops after the import started, do NOT
import again: wait 2 minutes and go to Step 4 (the record may already exist).

## Step 4: Read back
1. Export again (same command as Step 1, output folder `<RUN>/export_after`; again exactly one `*.zip`), then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in
`ORA_EQUIPMENT_RESOURCE_INSTANCE.csv` (this is ONE new row; the compare prints every prefix value of it, so the line reads `rows added 1 ['<NAME>', '<RES>']`; labor file: added 0). Other rows with your prefix (earlier test records) may also be listed as added if they were made after
your before-export; existing rows changed or missing must be 0.
2. REST (read only):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" productionResources "q=ResourceCode='<RES>'" --fields OrganizationCode,ResourceCode,ResourceInstancesCount
```
Expected (VERIFIED): `ResourceInstancesCount` = the Prerequisite 2 value + 1. There is no REST resource for the instances themselves (`resourceInstances`, `equipmentInstances`, `productionResourceInstances` give HTTP 404, VERIFIED); the export compare is the main read-back.

## Rules and limits
- `EquipmentInstanceCode` maximum length: 30 is a GUESS (a 17-character code was VERIFIED).
- Linking `AssetNumber` ties the instance to a real asset: not done here.
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import
  merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with
  a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_M1_EQ1` of own resource `GAPFILL_AB_M1_RS1`, ProcessId 100004744494352: equipment instances 11 -> 12, labor 32 unchanged, existing changed 0; REST ResourceInstancesCount 0 -> 1.
