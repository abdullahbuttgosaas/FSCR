---
task_code: CST_MANAGE_COST_COMPONENT_MAPPINGS
---
# Manage Cost Component Mappings (CST_MANAGE_COST_COMPONENT_MAPPINGS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.1. v1.0.1: Prerequisite 2 now gives the command that shows the predefined component codes (`--grep` hides them). ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A cost component mapping group says which cost element receives each incoming cost component (item price, freight, tax variances and so on) and, optionally, how cost elements map to other cost elements. A cost profile names one mapping group. This skill creates one new mapping group with one component row that maps a predefined component to your own cost element; no cost profile uses it.

Use this skill to create a NEW cost component mapping group through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new record's code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters |
| `<SET>` | the reference data set of the group (`COMMON` in our test) |
| `<CE>`, `<CE_SET>` | your own cost element code and its set (Prerequisite 1) |
| `<COMPONENT>` | a predefined cost component code, for example `FREIGHT` (read `SourceCostComponentCode` values from Step 1's export) |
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
1. A cost element of your own. Use the skill `manage-cost-elements` (same `gaps-filled/cost-management` folder); if it already exists, do not create it again. Check it in the export of task `CST_MANAGE_COST_ELEMENTS` (run Step 1's export command with `--task-code CST_MANAGE_COST_ELEMENTS` into `<RUN>/export_ce`, then `inspect_export.py <RUN>/export_ce/*.zip --grep <CE>`). `<CE>` is its `CostElementCode`, `<CE_SET>` its `SetCode` (VERIFIED with an own OVERHEAD element in `COMMON`).
2. `<COMPONENT>`: a predefined cost component code (it is only referenced). After Step 1's export, list the detail rows (codes only, no user names; `--grep <NAME>` alone does not show them):
```bash
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 40
```
Pick a `SourceCostComponentCode` from a row of `ORA_COST_COMPONENT_GROUP_DETAIL.csv` with `SourceCode` `PRE_DEFINED` (VERIFIED: `FREIGHT`; others seen: `ITEM_PRICE`, `DEFAULT_COST_COMPONENT`). Any of your own earlier cost elements may be reused as `<CE>` (search the cost elements export for your prefix).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_COST_COMPONENT_MAPPINGS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `CST_COST_COMPONENT.csv` (one row per mapping group: 4 rows when this skill was written; counts grow with test records), `ORA_COST_COMPONENT_GROUP_DETAIL.csv` (component to cost element rows: 18) and `ORA_COST_COMPONENT_GROUP_ELEMENT_DETAIL.csv` (cost element to cost element rows: 6). A group with no detail rows also exists. Use `--rows 3` to see full sample rows.
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "CST_COST_COMPONENT.csv": [
    {"ComponentGroupCode": "<NAME>", "SetCode": "<SET>", "Name": "<NAME>", "Description": "<NAME> test mapping",
     "ObjectVersionNumber": "1"}
  ],
  "ORA_COST_COMPONENT_GROUP_DETAIL.csv": [
    {"CST_COST_COMPONENT.ComponentGroupCode": "<NAME>", "CST_COST_COMPONENT.SetCode": "<SET>", "SetCode": "<SET>",
     "SourceCostComponentCode": "<COMPONENT>", "SourceSetCode": "COMMON", "SourceCode": "PRE_DEFINED",
     "CostElementCode": "<CE>", "ComponentMappingType": "COMPONENTS", "CapitalizationFlag": "Y",
     "ObjectVersionNumber": "1"}
  ]
}
```
**`ObjectVersionNumber` `1` is required on every row** (VERIFIED: without it the whole import fails with "Insufficient data received from the service" for all three objects and creates nothing). `SourceSetCode` is the set of the predefined component as the export shows it (`COMMON` in our test). The cost element must be in a set the group can use (VERIFIED: `<CE_SET>` = `<SET>` = `COMMON`).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len ComponentGroupCode=30
```
It must print `wrote ... load.zip` with 1 row in `CST_COST_COMPONENT.csv`, 1 row in `ORA_COST_COMPONENT_GROUP_DETAIL.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_COST_COMPONENT_MAPPINGS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `CST_COST_COMPONENT.csv` and in `ORA_COST_COMPONENT_GROUP_DETAIL.csv` (`rows added 1` each; the detail line's list shows every prefix value of that ONE row, so it also prints `<CE>` when `<CE>` has your prefix). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. There is no REST resource for this object (VERIFIED: GET returns HTTP 404 for the names tried: `costComponentMappings`, `costComponentGroups`). The export compare in step 1 is the proof.

## Rules and limits
- Create a NEW mapping group only; never change one that a cost profile uses (it changes how live receipts are costed).
- Do not put the test group on a cost profile that items or cost organizations use.
- `ComponentGroupCode` maximum 30 is a GUESS (an 18-character code was VERIFIED).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own try 1 `GAPFILL_AB_CM3_MP1` without `ObjectVersionNumber`, ProcessId 100004743559852: refused ("Insufficient data received from the service", 3 objects failed, nothing created). Try 2 `GAPFILL_AB_CM3_MP2` with `ObjectVersionNumber 1`, component `FREIGHT` to own element `GAPFILL_AB_CM1_CE1`, ProcessId 100004743559884: groups 4 -> 5, component rows 18 -> 19, existing changed 0.
