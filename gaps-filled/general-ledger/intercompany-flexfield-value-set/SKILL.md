# Manage Intercompany Flexfield Value Set (ORA_FUN_MANAGE_INTERCOMPANY_FLEXFIELD_VALUE_SET) - FSM CSV

## What it is and when to use
A value set is a list of allowed values used by flexfield segments (for intercompany: the Financials Common (FUN)
flexfields). Use this skill to create a NEW independent text value set with its values through this task's FSM CSV
import. It never updates an existing value set or value. VERIFIED: the import loaded the value set and one value, the
task's FSM export lists both after the load (compare PASS), and REST reads them back.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Intercompany Flexfield Value Set" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | your test prefix; every new code starts with it | `MYCO_` |
| `<VS>` | new value set code, letters/digits/underscore (15 characters loaded fine) | `MYCO_IC_VS1` |
| `<VS_DESC>` | value set description | `Intercompany test value set` |
| `<VALUE>` | new value; at most `MaximumLength` (30) characters (14 loaded fine) | `MYCO_IC_V1` |
| `<VALUE_DESC>` | description of the value | `Test value` |
| `<FUN_MODULE>` | module id of the Financials Common application; read it live (Prerequisite 1) | |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python` with `PYTHONUTF8=1`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>/before <RUN>/after`. One export ZIP per folder. The export ZIP name holds
the environment name: never share it. REST answers hold server addresses and user names: show only the fields you need
(e.g. `grep -E '"count"|"ValueSetCode"|"ModuleId"|"Value"|"EnabledFlag"'`).

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Read `<FUN_MODULE>` from a lookup type Oracle ships in the Financials Common application (read-only):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='FUN_TRANSACTION_CLASS'" --query "fields=LookupType,ModuleId" --token-cache auto --no-open-browser`
   (`"count": 1`; use its `ModuleId`). VERIFIED that this module id loads and REST shows it on the value set.
   GUESS: that the value set then shows on the "Manage Intercompany Flexfield Value Set" page (not checked on the screen).
2. The code is free: `python3 <REST> /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<VS>'" --token-cache auto --no-open-browser` -> `"count": 0`.
3. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers and the "before" state)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FUN_MANAGE_INTERCOMPANY_FLEXFIELD_VALUE_SET --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `FND_APP_FLEX_VALUE_SET.csv`, `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv`,
`ORA_APPLICATION_FLEXFIELD_RELATED_VALUE_SET.csv`, `ORA_APPLICATION_FLEXFIELD_RELATED_VALUE_SET_VALUE.csv`,
`ORA_APPLICATION_FLEXFIELD_VALUE_SET_VALIDATION_VIEW_OBJECT.csv`, `ORA_FND_APP_FLEX_VALUE_SET_VALIDATION_TABLE.csv`.
On a fresh environment they can all have 0 rows (VERIFIED): the export lists only value sets of this task's module.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <VS>` -> no `row:` lines
(plus Prerequisite 2 `"count": 0`). If the code exists, pick a new one; never re-send it.

## Build rows (JSON)
`<RUN>/rows.json` (column style copied from a working independent value set in another task's live export):
```json
{"FND_APP_FLEX_VALUE_SET.csv": [{"ValueSetCode": "<VS>", "ModuleId": "<FUN_MODULE>", "Description": "<VS_DESC>", "ValidationType": "INDEP", "ValueDataType": "VARCHAR2", "ValueSubtype": "TEXT", "MaximumLength": "30", "UppercaseOnlyFlag": "N", "ZeroFillFlag": "N", "SecurityEnabledFlag": "N"}],
 "ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv": [{"FND_APP_FLEX_VALUE_SET.ValueSetCode": "<VS>", "Value": "<VALUE>", "Description": "<VALUE_DESC>", "EnabledFlag": "N"}]}
```
`EnabledFlag` `N` keeps a test value out of use; set `Y` for a value people should pick (both load the same way; `N` VERIFIED).
All other columns stay empty (the CreatedBy/LastUpdatedBy/LastUpdateLogin columns too).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --max-len 30 --out <RUN>/<VS>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<VS>.zip --match <PREFIX>` shows
exactly one `row:` in `FND_APP_FLEX_VALUE_SET.csv` and one per value in `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<VS>.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Flexfield Value Set" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0;
log `ValueSetSD.xml ... A total of 2 rows were processed. 0 rows of them failed`. About 2 minutes. Keep `fsm_process_id`.
Never import the same ZIP twice; on a refusal read `log_messages` in `<RUN>/import/import_result.json` (a refused row creates nothing).

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FUN_MANAGE_INTERCOMPANY_FLEXFIELD_VALUE_SET --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   -> (for one value set with one value, on an empty before export, VERIFIED)
   `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`
3. `python3 <REST> /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<VS>'" --query "fields=ValueSetId,ValueSetCode,ModuleId,ValidationType,ValueDataType,ValueSubtype,MaximumLength" --token-cache auto --no-open-browser`
   -> `"count": 1`, `ModuleId` = `<FUN_MODULE>`, `INDEP`, `VARCHAR2`, `TEXT`, `30`.
4. `python3 <REST> "/fscmRestApi/resources/11.13.18.05/valueSets/<VS>/child/values" --token-cache auto --no-open-browser`
   -> `"count": 1` with `<VALUE>`. The path key is the value set CODE; the numeric ValueSetId gives HTTP 404 (VERIFIED).

## Rules and limits
- New value sets and values only; never put an existing value set's or value's row in the ZIP (merge by key = update).
- Values must fit `MaximumLength` (30 here); value set codes 15 characters loaded fine (longer: GUESS, Oracle's limit not tested).
- Only INDEP / VARCHAR2 / TEXT was tested. Table-validated or dependent value sets need the other CSVs: GUESS, not tested.
- Alternative (not needed here, GUESS): REST POST `/fscmRestApi/resources/11.13.18.05/valueSets` and its `child/values`, new records only.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 value set `FSCRT_SS_GF_VS1` (Financials Common module id, INDEP, VARCHAR2, TEXT, 30) with value `FSCRT_SS_GF_V1`
(disabled) -> ProcessId 4503342, Succeeded 1/1 (2 rows processed, 0 failed). Compare: added_prefix_rows=2,
removed_or_changed_existing_rows=0 -> PASS. REST: value set count 1, values count 1.
