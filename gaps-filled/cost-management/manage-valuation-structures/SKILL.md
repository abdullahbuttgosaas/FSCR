---
task_code: CST_MANAGE_VALUATION_STRUCTURES
---
# Manage Valuation Structures (CST_MANAGE_VALUATION_STRUCTURES): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A valuation structure says at which level inventory is valued (for example cost organization + inventory organization), for asset, expense or consigned inventory. It belongs to a reference data set and is used by cost profiles. This skill creates one new valuation structure; no cost profile uses it until someone picks it.

Use this skill to create a NEW valuation structure through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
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
| `<SET>` | a reference data set code used in the export (`COMMON` in our test) |
| `<MODE>`, `<TYPE>`, `<INSTANCE>`, `<KFF>` | the attribute set: values seen in the export (see Step 2) |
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
None. The record stands alone (VERIFIED: it loaded with no other record created first).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_VALUATION_STRUCTURES --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `CST_VALUATION_STRUCTURE.csv` (every valuation structure: 8 rows in our test, columns `SetCode, ValStructureCode, ValStructureDesc, ValStructureModeCode, ValStructureTypeCode, StructureInstanceCode, KeyFlexfieldCode`). Use `--rows 100` to see all rows; you need them in Step 2.
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "CST_VALUATION_STRUCTURE.csv": [
    {"SetCode": "<SET>", "ValStructureCode": "<NAME>", "ValStructureDesc": "<NAME> test valuation structure",
     "ValStructureModeCode": "<MODE>", "ValStructureTypeCode": "<TYPE>", "StructureInstanceCode": "<INSTANCE>",
     "KeyFlexfieldCode": "<KFF>"}
  ]
}
```
**The attribute set must be new in `<SET>`** (VERIFIED): a row with the same `SetCode`, `ValStructureModeCode`, `ValStructureTypeCode`, `StructureInstanceCode` and `KeyFlexfieldCode` as an existing structure is refused with `CST_VSTRC_DUPLICATE_STRUCT_E` ("... has the same set of attributes as the valuation structure ..."). The same combination in ANOTHER set is allowed (VERIFIED). List the export rows (`inspect_export.py <zip> --rows 100`) and pick a combination that no row of your `<SET>` has, using only values seen in the export: mode `AUTO` or `BOTH`; type `ASSET` or `EXPENSE` with key flexfield `VALU` and an instance such as `COST_ORG_INV_ORG`, `COSTORG_INVORG_SUBINVORG_GRADE` or `COSTORG_INVORG_COUNTRY`; type `CONSIGNED` goes with key flexfield `CONS` (instances `OWNTYPE_...`). VERIFIED: `COMMON` + `BOTH` + `EXPENSE` + `COST_ORG_INV_ORG` + `VALU` (now taken by our test; pick another, for example `AUTO` instead of `BOTH`).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len ValStructureCode=30
```
It must print `wrote ... load.zip` with 1 row in `CST_VALUATION_STRUCTURE.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_VALUATION_STRUCTURES --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `CST_VALUATION_STRUCTURE.csv` (ONE new row). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. There is no REST resource for this object (VERIFIED: GET returns HTTP 404 for the names tried: `valuationStructures`). The export compare in step 1 is the proof.

## Rules and limits
- Create a NEW valuation structure only; never change one used by a cost profile.
- A refused duplicate creates nothing: pick another combination and confirm with a new export before the next try.
- `ValStructureCode` maximum 30 is a GUESS (an 18-character code was VERIFIED).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_CM2_VS1` (COMMON, BOTH, EXPENSE, COST_ORG_INV_ORG, VALU), ProcessId 100004744521707: structures 8 -> 9, existing changed 0. First try with type ASSET (ProcessId 100004744525175) was refused with `CST_VSTRC_DUPLICATE_STRUCT_E` (same attributes as an existing structure; nothing created).
