# Manage Subledger Accounting Lookups (XLA_MANAGE_SUBLEDGER_ACCOUNTING_LOOKUPS) - FSM CSV

## What it is and when to use
Subledger Accounting lookups are code lists of the Subledger Accounting (XLA) application (view application id 602),
for example multiperiod accounting classes. Use this skill to create a NEW lookup type with its codes through this
task's FSM CSV import. It never updates an existing type or code. VERIFIED: the import loaded the type and code, and
the task's FSM export lists both afterwards (compare PASS). The REST lookup resources (`standardLookups`,
`commonLookups`, `setEnabledLookups`) do NOT show view application 602 lookups (count 0 even for Oracle's own XLA
types, VERIFIED), so the FSM export is the read-back.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Subledger Accounting Lookups" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<TYPE>` | new lookup type, upper case, letters/digits/underscore (15 characters loaded fine) | `MYCO_XLA_CLASS` |
| `<TYPE_MEANING>` / `<TYPE_DESC>` | display name and description of the type | `Deferral classes` |
| `<CODE>` | new lookup code (15 characters loaded fine) | `MYCO_DEFER` |
| `<CODE_MEANING>` / `<CODE_DESC>` | display name and description of the code | `Deferral` |
| `<XLA_MODULE>` | module id of the Subledger Accounting shared-objects module; read it from the export (Prerequisite 1) | |
| `<ENABLED>` | `Y` or `N` for the code (`N` loaded fine) | `N` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. Keep one export ZIP per folder (`before/`, `after/`). The export ZIP
name holds the environment name: never share it. REST answers hold server addresses and user names: show only the
fields you need.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Export (read-only; gives the CSV headers and the module id)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_ACCOUNTING_LOOKUPS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED): `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv`
(Oracle-owned types are not listed: 0 rows unless user-created types exist), `FUN_APP_GENERIC_LOOKUP.csv`,
`FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv` (codes that were added or changed in XLA types, a few rows).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <TYPE>` -> no `row:` lines.
(REST cannot check this: it never lists view application 602 types.)

## Prerequisites
1. `<XLA_MODULE>`: read it from any row of `FUN_APP_GENERIC_LOOKUP.csv` in the export (read-only):
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 1`
   -> use its `ModuleId`; the same row shows `ModuleKey` = `FinXlaSharedObj`, `ModuleType` = `LBA`,
   `ViewApplicationId` = `602` (VERIFIED). REST cannot give it: `standardLookups q=LookupType='<an ORA_XLA_ type>'`
   returns `"count": 0` (VERIFIED). If the export has 0 code rows, GUESS: ask an implementer for the module id; do not invent it.
   Without a module id the row is refused (JBO-27014 ModuleId required; VERIFIED on the sibling Intercompany lookups task).
2. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Build rows (written in full)
`<RUN>/rows.json`:
```json
{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv": [{"LookupType": "<TYPE>", "ViewApplicationId": "602", "CustomizationLevel": "U", "InsertLookupCode": "true", "DeleteLookupCode": "true", "DeleteLookupType": "true", "Meaning": "<TYPE_MEANING>", "Description": "<TYPE_DESC>", "ModuleId": "<XLA_MODULE>", "ModuleId1": "<XLA_MODULE>", "ModuleKey": "FinXlaSharedObj", "ModuleType": "LBA", "ChangeSinceLastRefresh": "N", "RestAccessSecured": "SECURE"}],
 "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv": [{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.LookupType": "<TYPE>", "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.ViewApplicationId": "602", "LookupType": "<TYPE>", "ViewApplicationId": "602", "Meaning": "<TYPE_MEANING>", "Description": "<TYPE_DESC>", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP.csv": [{"LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "602", "SetCode": "COMMON", "Meaning": "<CODE_MEANING>", "Description": "<CODE_DESC>", "EnabledFlag": "<ENABLED>", "UpdateStartDate": "true", "ModuleId": "<XLA_MODULE>", "ModuleKey": "FinXlaSharedObj", "ModuleType": "LBA", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv": [{"FUN_APP_GENERIC_LOOKUP.LookupType": "<TYPE>", "FUN_APP_GENERIC_LOOKUP.LookupCode": "<CODE>", "FUN_APP_GENERIC_LOOKUP.ViewApplicationId": "602", "FUN_APP_GENERIC_LOOKUP.SetCode": "COMMON", "LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "602", "Meaning": "<CODE_MEANING>", "Description": "<CODE_DESC>", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}]}
```
The code rows follow the working code rows of this task's export; the type rows follow the verified Intercompany
lookups pattern with view application 602 and the XLA module (VERIFIED: loaded as written).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <TYPE> --stamp-now --out <RUN>/<TYPE>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<TYPE>.zip --match <TYPE>` shows one `row:` per CSV (4).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<TYPE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Subledger Accounting Lookups" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0 (Oracle
counts the type object; log shows LookupTypeGeneric1 and LookupGeneric1 "Completed successfully"). About 2 minutes.
Keep `fsm_process_id`. Never import the same ZIP twice; on a refusal read `log_messages` in
`<RUN>/import/import_result.json` (a refused row creates nothing).

## Read back
1. `mkdir -p <RUN>/after` and
   `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_ACCOUNTING_LOOKUPS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <TYPE>`
   -> expected last line (VERIFIED with one type and one code):
   `SUMMARY added_prefix_rows=4 removed_or_changed_existing_rows=0 -> PASS`
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <TYPE>` shows `ModuleId` =
   `<XLA_MODULE>`, `ViewApplicationId` = `602` and your `EnabledFlag`.
4. REST is not a read-back here: `standardLookups q=LookupType='<TYPE>'` stays `"count": 0` (VERIFIED).

## Rules and limits
- New types and codes only. Never add a code to an existing type (Oracle's XLA types drive accounting) and never put an
  existing type's or code's row in the ZIP (merge by key = update).
- Codes loaded disabled (`EnabledFlag` `N`) are still listed by the export (VERIFIED).
- Length limits beyond 15 characters were not tested (GUESS: lookup type and code allow 30).
- GUESS: the new type shows on the "Manage Subledger Accounting Lookups" page (not checked on the screen).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Type `FSCRT_SS_GF_XL1` with code `FSCRT_SS_GF_XC1` (disabled), view application 602, XLA module id from the export ->
first try, ProcessId 4503351, Succeeded 1/1/0. Compare: `SUMMARY added_prefix_rows=4 removed_or_changed_existing_rows=0 -> PASS`.
REST `standardLookups` count 0 for the new type and for Oracle's XLA types.
