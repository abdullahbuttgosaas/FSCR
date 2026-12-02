# Manage Production Value Sets (ORA_WIS_MANAGE_PRODUCTION_VALUE_SETS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Manufacturing module, 2026-12-03. Version 1.0.0 (made from the tested Maintenance value sets skill). ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
Value sets are lists of valid values that validate flexfield segments (for example production and work definition flexfield attributes). This skill creates a new independent character value set with one value, owned by the Production (work execution) module; no flexfield uses it.

Use this skill to create a NEW independent value set (owned by the Production module) through the setup task's FSM CSV import (task-level export, then a task-level
import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare and REST `valueSets`. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/manufacturing/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new record's code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 60 characters |
| `<MODULE>` | the Production module id, read live (Prerequisite 1) |
| `<VALUE>` | a value containing `<PREFIX>`, at most 20 characters |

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
1. Read the Production module id live from a seeded Production lookup type (never type an id from another environment):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" "standardLookups/ORA_WIS_CHARGE_TYPE" --fields LookupType,ModuleId
```
The `ModuleId` printed is `<MODULE>` (VERIFIED: a value set with this ModuleId loaded and reads back).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_WIS_MANAGE_PRODUCTION_VALUE_SETS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new
folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `FND_APP_FLEX_VALUE_SET.csv` (every value set of every module, several hundred rows: 652 in our test), `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv` and four files for related, table- and view-validated value sets (they may hold rows in the export; your package leaves them with no rows). The export can take several minutes; an HTTP 500 on the first try was seen once (VERIFIED): run it again into a new folder.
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
  "FND_APP_FLEX_VALUE_SET.csv": [
    {"ValueSetCode": "<NAME>", "Description": "<NAME> test value set", "ModuleId": "<MODULE>",
     "ValidationType": "INDEP", "ValueDataType": "VARCHAR2", "ValueSubtype": "TEXT", "MaximumLength": "20",
     "UppercaseOnlyFlag": "N", "ZeroFillFlag": "N", "SecurityEnabledFlag": "N"}
  ],
  "ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv": [
    {"FND_APP_FLEX_VALUE_SET.ValueSetCode": "<NAME>", "Value": "<VALUE>", "Description": "<VALUE> test value",
     "EnabledFlag": "Y", "SummaryFlag": "N"}
  ]
}
```
`ModuleId` is required (without it the insert fails with ORA-01400; seen in the Inventory gap skill). The value must fit `MaximumLength`.

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops
when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len Value=20 --max-len ValueSetCode=60
```
It must print `wrote ... load.zip` with 1 row in each file you filled and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_WIS_MANAGE_PRODUCTION_VALUE_SETS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
`FND_APP_FLEX_VALUE_SET.csv` and `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv` (ONE new row each; the value line reads `rows added 1 ['<VALUE>', '<NAME>']` because the compare prints every prefix value of the row; other files: added 0). Other rows with your prefix (earlier test records) may also be listed as added if they were made after
your before-export; existing rows changed or missing must be 0.
2. REST (read only):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" valueSets "q=ValueSetCode='<NAME>'" --fields ValueSetCode,ModuleId,ValidationType,ValueDataType,MaximumLength
```
Expected (VERIFIED): `count 1`, `ModuleId` = `<MODULE>`, `ValidationType` INDEP, `MaximumLength` 20.

## Rules and limits
- Create a NEW value set only; adding values to an existing value set changes a list other people use.
- `ValueSetCode` maximum 60 is a GUESS from FND_VS_VALUE_SETS (a 17-character code was VERIFIED).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import
  merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with
  a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_MF1_VS1` with value `GAPFILL_AB_MF1_V1`, ProcessId 100004744519741: value sets 652 -> 653, values 3204 -> 3205, existing changed 0; REST `valueSets` count 1 with the Production ModuleId (the one `ORA_WIS_CHARGE_TYPE` shows).
