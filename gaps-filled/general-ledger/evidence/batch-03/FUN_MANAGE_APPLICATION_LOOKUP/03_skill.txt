# Manage Intercompany Lookups (FUN_MANAGE_APPLICATION_LOOKUP) - FSM CSV

## What it is and when to use
Intercompany lookups are code lists of the Financials Common (FUN) application used by intercompany processing. Use this
skill to create a NEW lookup type with its codes through this task's FSM CSV import. It never updates an existing type
or code. VERIFIED: the import of this task loaded the type and code, and REST reads them back. Note: this task's FSM
export does not list user-created lookup types (it stayed empty after the load), so the proof is the import result plus REST.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Intercompany Lookups" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<TYPE>` | new lookup type, upper case, letters/digits/underscore (15 characters loaded fine) | `MYCO_IC_REASONS` |
| `<TYPE_MEANING>` / `<TYPE_DESC>` | display name and description of the type | `Intercompany reasons` |
| `<CODE>` | new lookup code (14 characters loaded fine) | `MYCO_RECHARGE` |
| `<CODE_MEANING>` / `<CODE_DESC>` | display name and description of the code | `Cost recharge` |
| `<FUN_MODULE>` | module id of the Financials Common application; read it live (Prerequisite 1) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. REST answers hold server addresses and user names: show only the fields
you need (e.g. `grep -E '"count"|"LookupType"|"LookupCode"|"ModuleId"'`).

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Read `<FUN_MODULE>` from a lookup type Oracle ships in the Financials Common application (read-only):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='FUN_TRANSACTION_CLASS'" --query "fields=LookupType,ModuleId" --token-cache auto --no-open-browser`
   (`"count": 1`; use its `ModuleId`). VERIFIED that this module id loads. GUESS: that the type then shows on the
   "Manage Intercompany Lookups" page (not checked on the screen).
   Without a module id the import refuses the row: JBO-27014 "Attribute ModuleId in LookupTypeEO is required" (VERIFIED).
2. The type is free: `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='<TYPE>'" --token-cache auto --no-open-browser` -> `"count": 0`.
3. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_APPLICATION_LOOKUP --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv`,
`FUN_APP_GENERIC_LOOKUP.csv`, `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv`. Usually 0 rows each. One ZIP per folder; its
name holds the environment name: never share it.

## Build rows (written in full)
`<RUN>/rows.json`:
```json
{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv": [{"LookupType": "<TYPE>", "ViewApplicationId": "0", "CustomizationLevel": "U", "InsertLookupCode": "true", "DeleteLookupCode": "true", "DeleteLookupType": "true", "Meaning": "<TYPE_MEANING>", "Description": "<TYPE_DESC>", "ModuleId": "<FUN_MODULE>", "ModuleId1": "<FUN_MODULE>", "ModuleKey": "FUN", "ModuleType": "APPLICATION", "ChangeSinceLastRefresh": "N", "RestAccessSecured": "SECURE"}],
 "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv": [{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.LookupType": "<TYPE>", "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.ViewApplicationId": "0", "LookupType": "<TYPE>", "ViewApplicationId": "0", "Meaning": "<TYPE_MEANING>", "Description": "<TYPE_DESC>", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP.csv": [{"LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0", "SetCode": "COMMON", "Meaning": "<CODE_MEANING>", "Description": "<CODE_DESC>", "EnabledFlag": "Y", "UpdateStartDate": "true", "ModuleId": "<FUN_MODULE>", "ModuleKey": "FUN", "ModuleType": "APPLICATION", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv": [{"FUN_APP_GENERIC_LOOKUP.LookupType": "<TYPE>", "FUN_APP_GENERIC_LOOKUP.LookupCode": "<CODE>", "FUN_APP_GENERIC_LOOKUP.ViewApplicationId": "0", "FUN_APP_GENERIC_LOOKUP.SetCode": "COMMON", "LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0", "Meaning": "<CODE_MEANING>", "Description": "<CODE_DESC>", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}]}
```
These rows were copied from a working lookup type in a live export (round trip) and changed only in names and module.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <TYPE> --stamp-now --out <RUN>/<TYPE>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<TYPE>.zip --match <TYPE>` shows one `row:` per CSV.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<TYPE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Lookups" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 1 loaded, 0 failed (Oracle counts the
type object). Keep `fsm_process_id`. Never import the same ZIP twice; on a refusal read `log_messages` in
`<RUN>/import/import_result.json` (a refused row creates nothing).

## Read back
1. `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='<TYPE>'" --query "fields=LookupType,ModuleId" --token-cache auto --no-open-browser`
   -> `"count": 1` with `ModuleId` = `<FUN_MODULE>`.
2. `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes" --token-cache auto --no-open-browser`
   -> `"count": 1` with `<CODE>`.
3. The FSM export of this task does not list it (VERIFIED, twice); do not expect a compare PASS here.

## Rules and limits
- New types and codes only; never put an existing type's row in the ZIP (merge by key = update).
- A type created by REST in another FUN sub-module (VERIFIED with an intercompany-transactions sub-module) is not listed by
  this task either; use the Financials Common module id above.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 `FSCRT_SS_GF_LT3` without ModuleId -> ProcessId 4502883, refused (JBO-27014 ModuleId required), nothing created.
Try 2 `FSCRT_SS_GF_LT4` / code `FSCRT_SS_GF_C4` with the Financials Common module id -> ProcessId 4502891, Succeeded 1/1;
REST: type count 1, code count 1. (Earlier probe: `FSCRT_SS_GF_LT2` / `C2` created by REST in an intercompany-transactions
sub-module; not listed by the task export.)
