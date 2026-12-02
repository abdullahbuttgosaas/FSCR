# Manage Maintenance Lookups (ORA_MNT_MANAGE_MAINTENANCE_LOOKUPS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.2. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
Maintenance lookups are the lists of values for maintenance work orders. The task covers two lookup types (VERIFIED from the export metadata scope): `ORA_MNT_WO_TYPE` (work order type, customization level S = system: no new codes) and `ORA_MNT_WO_SUB_TYPE` (work order subtype, level U = user: new codes allowed). This skill adds one new DISABLED code to `ORA_MNT_WO_SUB_TYPE`; a disabled code is not offered on any work order, and the type itself is sent unchanged.

Use this skill to create a NEW disabled lookup code on the maintenance work order subtype lookup through the setup task's FSM CSV import (task-level export, then a task-level
import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare and REST `standardLookups` (type and `lookupCodes`). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/maintenance/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new record's code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters |
| `<TYPE>` | `ORA_MNT_WO_SUB_TYPE` (the only type of this task that takes new codes) |
| `<TODAY>` | today as `YYYY/MM/DD` |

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
1. Read the type live and check it takes new codes (never type a ModuleId from another environment):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" "standardLookups/<TYPE>" \
  --fields LookupType,Meaning,Description,ModuleId,CustomizationLevel,RestAccessSecured
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" "standardLookups/<TYPE>/child/lookupCodes" limit=500 \
  --fields LookupCode,Meaning,EnabledFlag,DisplaySequence,StartDateActive
```
`CustomizationLevel` must be `U` or `E` (VERIFIED `U`); `S` means Oracle refuses new codes: stop. Keep the six type
values exactly as printed: they go unchanged into Step 2 (the FSM lookup package needs the parent type row in the
same ZIP for a new code to be processed). Note the number of codes (`count`) and check `<NAME>` is not among them
and your Meaning is not used by another code.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_MNT_MANAGE_MAINTENANCE_LOOKUPS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new
folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `FND_APP_STANDARD_LOOKUP.csv`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv`. Two normal cases (both VERIFIED): (a) nobody added a code through this task yet: both files have 0 rows; (b) a code was added before (also an earlier test code): the export lists the whole type, 1 type row and all its codes (for example 7).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for
rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines
with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another
`<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` (Steps 2 and 4, `rest_read.py`) take absolute paths and run from any folder;
only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the package
Unzip the export, then build a package with the type row UNCHANGED (values from Prerequisite 1) and your new code:
```bash
mkdir -p "<RUN>/unz" && python3 -c "import zipfile,glob,sys; zipfile.ZipFile(glob.glob(sys.argv[1]+'/*.zip')[0]).extractall(sys.argv[2])" "<RUN>/export_before" "<RUN>/unz"
python3 -I "<GF_SCRIPTS>/build_csv_package.py" --export-dir "<RUN>/unz" --out "<RUN>/load.zip" --prefix <PREFIX> \
  --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode \
  --row "FND_APP_STANDARD_LOOKUP.csv|LookupType=<TYPE>|Meaning=<type Meaning>|Description=<type Description>|ModuleId=<type ModuleId>|CustomizationLevel=<type CustomizationLevel>|RestAccessSecured=<type RestAccessSecured>" \
  --row "ORA_FND_APP_STANDARD_LOOKUP_CODE.csv|FND_APP_STANDARD_LOOKUP.LookupType=<TYPE>|LookupCode=<NAME>|Meaning=<NAME> test subtype|Description=<NAME> test code|EnabledFlag=N|StartDateActive=<TODAY>|DisplaySequence=990"
```
Expected (VERIFIED): `FND_APP_STANDARD_LOOKUP.csv: 1 row(s)`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv: 1 row(s)`,
`ZIP: ...load.zip`. The builder refuses a `LookupCode` without `<PREFIX>` or one already in the export. A value may
contain `=` but not `|`. `EnabledFlag` must stay `N` (a test code must not be offered on work orders).

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_MNT_MANAGE_MAINTENANCE_LOOKUPS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
1. Export again into `<RUN>/export_after` (Step 1 command), then:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
`RESULT: PASS`, with `<NAME>` added in `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv` and existing changed or missing 0. When
the before-export was empty, the after-export shows the type row and all seeded codes as new rows without your
prefix (VERIFIED: type 0 -> 1, codes 0 -> 7); that is the export filling up, not a change: the REST check below proves it.
In case (b) the normal result is type 1 -> 1 and codes n -> n+1 (VERIFIED: 7 -> 8).
2. REST: run both Prerequisite 1 commands again. Expected (VERIFIED): the six type values identical to before; codes
`count` = before + 1; `<NAME>` with your Meaning and `EnabledFlag` `N`; every other code unchanged.

## Rules and limits
- Only `ORA_MNT_WO_SUB_TYPE` takes new codes; `ORA_MNT_WO_TYPE` is level S (VERIFIED) and the CSV refuses new codes on S types (seen on other modules; GUESS here).
- `LookupCode` and `Meaning` maximum 30 and 80 characters (GUESS from FND_LOOKUP_VALUES); a 17-character code was VERIFIED.
- Never change a seeded code (Meaning, EnabledFlag, dates): send only your new code.
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import
  merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with
  a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_M1_LK1` on `ORA_MNT_WO_SUB_TYPE`, disabled, ProcessId 100004744493428: export type 0 -> 1, codes 0 -> 7
(added `GAPFILL_AB_M1_LK1`, existing changed 0); REST type unchanged (level U), codes 6 -> 7, new code `EnabledFlag` N.
