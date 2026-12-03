---
task_code: ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS
---
# Manage Project Attribute Defaults (ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.1. v1.0.1: `<NAME>` defined (= `<ORG>`), helper `--prefix` picks your own template, notes on the 4 objects and project numbers (fresh tester). ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
Project attribute defaults give an inventory organization a default project (and optionally task, contract, funding source and project costing attributes) for project-driven supply chain transactions that do not carry project details. The default is one row per organization. This skill adds one row for an inventory organization of your own, so no real transaction is affected.

Use this skill to create a NEW project attribute default row through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<ORG>` | your own test inventory organization WITH project tracking (Prerequisite 1): `<PREFIX>` plus a short suffix, at most 18 characters |
| `<PROJECT>` | an active project's `ProjectNumber` (Prerequisite 2; only referenced, never changed) |
| `<NAME>` | the same value as `<ORG>` (Step 1 and the rules below use this name) |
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
1. An inventory organization of your own with project tracking (`ProjectReferenceEnabled` 1). Oracle refuses any other organization (VERIFIED: a test plant without project tracking gave `FND_CMN_INVALID_ATTRB_API_SERV` "The value of the attribute Organization isn't valid"). Never use a real organization (the default would apply to its live transactions). Check whether yours exists:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationCode
```
If `count 0`, make it by the FSM CSV of task `INV_MANAGE_INVENTORY_ORGANIZATIONS` (VERIFIED):
a. Export (same command as Step 1 below, with `--task-code INV_MANAGE_INVENTORY_ORGANIZATIONS` and output folder `<RUN>/export_io`).
b. Build the row (copies a working self-master project-tracked organization of the export; prints only codes; `--prefix` makes it copy an organization of your own when one exists; `--template <CODE>` picks one by code):
```bash
python3 "<GF_SCRIPTS>/project_plant_row.py" "<RUN>/export_io/"*.zip <ORG> "<RUN>/io_rows.json" --prefix <PREFIX>
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_io/"*.zip --rows "<RUN>/io_rows.json" --prefix <PREFIX> --out "<RUN>/io.zip"
```
c. Import it with the Step 3 command below, but `--task-code INV_MANAGE_INVENTORY_ORGANIZATIONS`, `--zip-file "<RUN>/io.zip"` and output folder `<RUN>/import_io`; want `IMPORT RESULT: OK (0 failed objects)` (the build writes 1 CSV row; the log counts 4 objects for it, VERIFIED), then the REST check above gives `count 1`. (REST does not show the project tracking flag; the default row in Step 3 is the proof that it is on.)
2. `<PROJECT>`: read an active project number live (only referenced; nothing changes on the project):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" projects "q=ProjectStatusCode='ACTIVE'" limit=5 --fields ProjectNumber,ProjectStatusCode
```
Project numbers may look like long ids (15 digits in our test); use the value exactly as REST shows it (VERIFIED).

Windows, Git Bash: give `<RUN>` as `E:/...`, never `/e/...`.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_RCS_PROJECT_ATTRIBUTE_DEFAULTS.csv` (columns `ProjectNumber, TaskNumber, OrganizationCode, ContractNumber, FundingSource, PjcContextCategory, PjcUserDefAttribute1..10`; 0 rows when this skill was written, other testers' rows may be there now).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "ORA_RCS_PROJECT_ATTRIBUTE_DEFAULTS.csv": [
    {"OrganizationCode": "<ORG>", "ProjectNumber": "<PROJECT>"}
  ]
}
```
Only the organization and the project are needed (VERIFIED). `TaskNumber`, `ContractNumber`, `FundingSource` and the costing attributes may stay empty. Before building, check that `<ORG>` has no row yet: `inspect_export.py "<RUN>/export_before/"*.zip --grep <ORG>` must print no `row:` line (one default per organization is the GUESS; never send a second one, it would update the first).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len OrganizationCode=18
```
It must print `wrote ... load.zip` with 1 row in `ORA_RCS_PROJECT_ATTRIBUTE_DEFAULTS.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<ORG>` as added in `ORA_RCS_PROJECT_ATTRIBUTE_DEFAULTS.csv` (ONE new row). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. No REST read-back is used for this row (`projectAttributeDefaults` HTTP 404, VERIFIED). The export compare in point 1 is the proof.

## Rules and limits
- Only your own project-tracked test organization; never a real one.
- New rows only; the CSV route has no delete, so the test row stays (harmless on an organization nobody uses).
- Organization codes longer than 18 characters are not tested (helper stops).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own try 1 on a test plant without project tracking (ProcessId 100004744527038): refused "Organization isn't valid", nothing created. Try 2 on own project-tracked plant `GAPFILL_AB_MF_O3F`, ProcessId 100004744526554: rows 0 -> 1, existing changed 0. Helper check: own organization `GAPFILL_AB_CM4_O1` made with `project_plant_row.py` (ProcessId 100004743560476, REST count 1) and its default row loaded (ProcessId 100004744525524).
