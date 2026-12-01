# Manage Storage Parameters (GL_MANAGE_STORAGE_PARAMETERS) - FSM CSV

## What it is and when to use
General Ledger storage parameters set the database storage (tablespace, extent sizes) that GL processes use for the
interface and index objects they create (for example GL_DAILY_POST_INT). Oracle ships one row per object. Use this skill
to add a NEW parameter row through the FSM setup task CSV import. Changing Oracle's rows changes how GL processes store
data for everyone: this skill never updates an existing row. New row: VERIFIED (loaded and read back live).
Note: a row only takes effect for an object name that a GL process uses (GUESS); a test row with a test name is inert.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Storage Parameters" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new object name (15 characters loaded fine) | `MYCO_GL_STAGE` |
| `<TYPE>` | object type: `T` table, `I` index (both VERIFIED in Oracle's rows) | `T` |
| `<TABLESPACE>` | a tablespace name used by Oracle's own rows in the export | |
| `<DESC>` | description | `Staging table storage` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder; its name holds the environment name, which the
export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. None for a new row. Take `<TABLESPACE>` and sensible sizes from Oracle's rows in the export (round trip values).
2. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_STORAGE_PARAMETERS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `GL_STORAGE_PARAMETER_DEF.csv` (ObjectName, ObjectType, InitialExtentSizeKb, NextExtentSizeKb, PctIncrease,
MaxExtents, TablespaceName, Description, PctFree). Look at Oracle's rows:
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3` (user-name values are hidden).
Name check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line.

## Build rows
```json
{"GL_STORAGE_PARAMETER_DEF.csv": [{"ObjectName": "<CODE>", "ObjectType": "<TYPE>", "InitialExtentSizeKb": "64", "NextExtentSizeKb": "64", "PctIncrease": "0", "MaxExtents": "999", "TablespaceName": "<TABLESPACE>", "Description": "<DESC>"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Storage Parameters" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 1 loaded, 0 failed. Keep `fsm_process_id`.
Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_STORAGE_PARAMETERS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
No REST resource was found; the export is the proof.

## Rules and limits
- Never put one of Oracle's rows (an existing ObjectName) in the ZIP: that changes storage for every GL process run.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_SP1` (T, 64/64 KB, 0 %, 999, a tablespace from Oracle's rows) -> FSM ProcessId 4502980, Succeeded 1/1;
compare PASS (`added_prefix_rows=1`, 0 changed).
