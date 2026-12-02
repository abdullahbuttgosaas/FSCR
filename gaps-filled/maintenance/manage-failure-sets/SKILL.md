# Manage Failure Sets (ORA_MNT_MANAGE_FAILURE_SETS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.2. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A failure set groups failure, cause and resolution codes that technicians record on maintenance work orders; it can be linked to assets or items. This skill creates a new, non-default failure set with no failure chains and no asset links, so no work order or asset uses it.

Use this skill to create a NEW failure set through the setup task's FSM CSV import (task-level export, then a task-level
import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare and REST `assetFailureSets`. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/maintenance/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new record's code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters |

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
None. A failure set stands alone (VERIFIED: it loaded with nothing created first). Failure chains (`ORA_MNT_FAILURE_CHAIN.csv`) and asset or item links (`ORA_MNT_FAILURE_ASSOCIATION.csv`) are optional and are left empty here.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_MNT_MANAGE_FAILURE_SETS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new
folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `ORA_MNT_FAILURE_SET.csv`, `ORA_MNT_FAILURE_SET_TRANSLATION.csv`, `ORA_MNT_FAILURE_CHAIN.csv`, `ORA_MNT_FAILURE_ASSOCIATION.csv`.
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
  "ORA_MNT_FAILURE_SET.csv": [
    {"FailureSetCode": "<NAME>", "DefaultFlag": "N", "FailureChainsEnforcedFlag": "N"}
  ],
  "ORA_MNT_FAILURE_SET_TRANSLATION.csv": [
    {"ORA_MNT_FAILURE_SET.FailureSetCode": "<NAME>", "FailureSetName": "<NAME> test failure set",
     "FailureSetDesc": "<NAME> test", "Language": "US", "SourceLang": "US"}
  ]
}
```
`DefaultFlag` must stay `N` (a default failure set would be offered on new work orders). `FailureChainsEnforcedFlag` `N` = technicians are not limited to defined chains (the set has none). One translation row in `US` was enough (VERIFIED).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops
when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len FailureSetCode=30
```
It must print `wrote ... load.zip` with 1 row in each file you filled and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_MNT_MANAGE_FAILURE_SETS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
`ORA_MNT_FAILURE_SET.csv` and `ORA_MNT_FAILURE_SET_TRANSLATION.csv` (chain and association files: added 0). Other rows with your prefix (earlier test records) may also be listed as added if they were made after
your before-export; existing rows changed or missing must be 0.
2. REST (read only):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" assetFailureSets "q=FailureSetCode='<NAME>'" \
  --fields FailureSetCode,FailureSetName,DefaultFlag,FailureChainsEnforcedFlag
```
Expected (VERIFIED): `count 1` and the row with `DefaultFlag` False and `FailureChainsEnforcedFlag` False.

## Rules and limits
- `FailureSetCode` maximum length: 30 is a GUESS (a 17-character code was VERIFIED).
- Adding chains: each chain row needs failure, cause and resolution codes that already exist (Manage Failure Codes); GUESS, not tested here.
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import
  merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with
  a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_M1_FS1`, ProcessId 100004744494209: failure sets 7 -> 8, translations 7 -> 8, chains and associations unchanged (5, 5), existing changed 0; REST `assetFailureSets` count 1.
