# Manage Federal Lookups (ORA_FV_MANAGE_FEDERAL_LOOKUPS) - FSM CSV

## What it is and when to use
Federal lookups are code lists of the U.S. Federal Financials application (lookup types `ORA_FV_...`). Use this skill to
create a NEW lookup type with its codes through this task's FSM CSV import. It never updates an existing type or code.
VERIFIED: the import of this task loaded the type and code, and REST reads them back. Note: this task's FSM export does
not list user-created lookup types (it stayed empty after the load), so the proof is the import result plus REST.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Federal Lookups" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<TYPE>` | new lookup type, upper case, letters/digits/underscore (15 characters loaded fine) | `MYCO_FV_REASONS` |
| `<TYPE_MEANING>` / `<TYPE_DESC>` | display name and description of the type | `Federal reasons` |
| `<CODE>` | new lookup code (15 characters loaded fine) | `MYCO_FV_REASON1` |
| `<CODE_MEANING>` / `<CODE_DESC>` | display name and description of the code | `Reason one` |
| `<FV_MODULE>` | module id of the U.S. Federal Financials application; read it live (Prerequisite 1) | |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before`, `<RUN>/after`). The export
file name holds the environment name: never share it. REST answers hold server addresses and user names: show only
the fields you need (e.g. `--query "onlyData=true"` and `grep -E '"count"|"LookupType"|"LookupCode"|"ModuleId"'`).

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Read `<FV_MODULE>`: list the federal lookup types Oracle ships and take the module most of them use (read-only):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType LIKE 'ORA_FV%'" --query "fields=LookupType,ModuleId" --query "limit=500" --query "onlyData=true" --token-cache auto --no-open-browser`
   VERIFIED: about 145 types in 3 modules; one module holds most of them (116), and so does `ORA_FV_FUND_TYPE`
   (`q=LookupType='ORA_FV_FUND_TYPE'` gives the same module with `"count": 1`). Use that module id.
   VERIFIED: `LookupType LIKE 'FV%'` returns 0 rows and an `or` of two LIKE filters returned 0 rows; use the single filter above.
   GUESS: that the type then shows on the "Manage Federal Lookups" page (not checked on the screen).
2. The type is free: `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='<TYPE>'" --query "fields=LookupType" --token-cache auto --no-open-browser` -> `"count": 0`.
3. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_FEDERAL_LOOKUPS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED): `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv`,
`FUN_APP_GENERIC_LOOKUP.csv`, `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv`. 0 rows each (VERIFIED), so there is no working row
to copy; the rows below were written in full.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <TYPE>` -> no `row:` lines,
and Prerequisite 2 gives `"count": 0`.

## Build rows (written in full)
`<RUN>/rows.json`:
```json
{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv": [{"LookupType": "<TYPE>", "ViewApplicationId": "0", "CustomizationLevel": "U", "InsertLookupCode": "true", "DeleteLookupCode": "true", "DeleteLookupType": "true", "Meaning": "<TYPE_MEANING>", "Description": "<TYPE_DESC>", "ModuleId": "<FV_MODULE>", "ModuleId1": "<FV_MODULE>", "ModuleType": "APPLICATION", "ChangeSinceLastRefresh": "N", "RestAccessSecured": "SECURE"}],
 "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv": [{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.LookupType": "<TYPE>", "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.ViewApplicationId": "0", "LookupType": "<TYPE>", "ViewApplicationId": "0", "Meaning": "<TYPE_MEANING>", "Description": "<TYPE_DESC>", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP.csv": [{"LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0", "SetCode": "COMMON", "Meaning": "<CODE_MEANING>", "Description": "<CODE_DESC>", "EnabledFlag": "N", "UpdateStartDate": "true", "ModuleId": "<FV_MODULE>", "ModuleType": "APPLICATION", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv": [{"FUN_APP_GENERIC_LOOKUP.LookupType": "<TYPE>", "FUN_APP_GENERIC_LOOKUP.LookupCode": "<CODE>", "FUN_APP_GENERIC_LOOKUP.ViewApplicationId": "0", "FUN_APP_GENERIC_LOOKUP.SetCode": "COMMON", "LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0", "Meaning": "<CODE_MEANING>", "Description": "<CODE_DESC>", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}]}
```
- `ModuleId` is required (without it: JBO-27014 "Attribute ModuleId in LookupTypeEO is required", VERIFIED on the
  intercompany lookups task with the same objects).
- `ModuleKey` is left out (empty): VERIFIED this loads. GUESS: the matching key would be `FV`; not needed.
- `EnabledFlag` `N` (disabled test code) loaded fine (VERIFIED); use `Y` for a code people should pick.

`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <TYPE> --stamp-now --out <RUN>/<TYPE>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<TYPE>.zip --match <TYPE>` shows one `row:` per CSV (4).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<TYPE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Federal Lookups" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0;
log lines `LookupTypeGeneric1` and `LookupGeneric1` "Completed successfully". About 70 seconds. Keep `fsm_process_id`.
Never import the same ZIP twice; on a refusal read `log_messages` in `<RUN>/import/import_result.json` (a refused row creates nothing).

## Read back
1. `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='<TYPE>'" --query "fields=LookupType,ModuleId,CustomizationLevel" --query "onlyData=true" --token-cache auto --no-open-browser`
   -> `"count": 1`, `ModuleId` = `<FV_MODULE>`, `CustomizationLevel` `U`.
2. `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes" --query "onlyData=true" --token-cache auto --no-open-browser`
   -> `"count": 1` with `<CODE>` and `EnabledFlag` `N`.
3. Optional export to `<RUN>/after` and
   `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <TYPE>`
   gives (VERIFIED) `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`: the task export does not
   list user-created types, so do not expect PASS here; the REST read-back is the proof. It does show nothing existing changed.

## Rules and limits
- New types and codes only; never put an existing type's row in the ZIP (merge by key = update).
- Codes seen working: type 15 characters, code 15 characters. GUESS: up to 30 characters (lookup standard).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1: type `FSCRT_SS_GF_FL1` / code `FSCRT_SS_GF_FC1` (disabled), federal module id, no ModuleKey -> ProcessId 4503347,
Succeeded 1/1. REST: type count 1 (module = federal module, level U), code count 1 (EnabledFlag N). Compare: 0 added,
0 changed -> CHECK (export does not list it).
