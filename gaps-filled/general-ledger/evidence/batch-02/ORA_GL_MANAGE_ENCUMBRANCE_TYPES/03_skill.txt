# Manage Encumbrance Types (ORA_GL_MANAGE_ENCUMBRANCE_TYPES) - FSM CSV

## What it is and when to use
An encumbrance type labels encumbrance journals (Commitment, Obligation, Invoice ...) in budgetary control and
encumbrance accounting. Use this skill to create a NEW encumbrance type through the FSM setup task CSV import. It never
updates an existing type. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project `project/<id>` with an active, bound Run Book that holds the task "Manage Encumbrance Types" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root (exports hold user names) | |
| `<CODE>` | new type name and code, letters/digits/underscore (15 characters loaded fine; limit not checked) | `MYCO_GRANT_ENC` |
| `<DESC>` | description, plain text | `Encumbrance for grant reservations` |
| `<ENABLED>` | `Y` usable, `N` not. Use `N` while testing | `N` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`;
below it is written `<RUN>/before/*.zip`. The file name names the environment: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`; the REST read below does not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in with their own login). A sign-in lasts about an hour; on 401/403 sign in again.

## Prerequisites
1. None for the type itself (stand-alone record). VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).
3. The code is free (read-only):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/encumbranceTypesLOV --query "q=EncumbranceTypeCode='<CODE>'" --token-cache auto --no-open-browser`
   must return `"count": 0`.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_MANAGE_ENCUMBRANCE_TYPES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip`
Files: `ORA_GL_ENCUMBRANCE_TYPE.csv` and `ORA_GL_ENCUMBRANCE_TYPE_TRANSLATION.csv` (parent column
`ORA_GL_ENCUMBRANCE_TYPE.EncumbranceType`). When you show rows, leave out CreatedBy/LastUpdatedBy (user names).

## Build rows
`<RUN>/rows.json` (name and code hold the same value):
```json
{"ORA_GL_ENCUMBRANCE_TYPE.csv": [{"EncumbranceType": "<CODE>", "EncumbranceTypeCode": "<CODE>", "Description": "<DESC>", "EnabledFlag": "<ENABLED>"}],
 "ORA_GL_ENCUMBRANCE_TYPE_TRANSLATION.csv": [{"ORA_GL_ENCUMBRANCE_TYPE.EncumbranceType": "<CODE>", "EncumbranceType": "<CODE>", "Description": "<DESC>", "Language": "US", "SourceLang": "US"}]}
```
Columns you leave out stay empty and Oracle uses its default.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Before importing, check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows one `row:` per CSV.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Encumbrance Types" --run-dir <RUN>/import`
The Task Hook steps inside need no typing. Expected: status contains `Succeeded`, 1 loaded, 0 failed (status is written with
an icon, e.g. `"✅ Succeeded"`). Keep `fsm_process_id` from `<RUN>/import/import_result.json`. Never import the same ZIP
twice; after a dropped connection wait 2 minutes and read back (`--resume-id <data_loader_request_id>` only re-reads a load).

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_MANAGE_ENCUMBRANCE_TYPES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS` (counts go from N to N+1).
3. REST: the GET of Prerequisite 3 now returns `"count": 1` with your code (it also shows the new `EncumbranceTypeId`).

## Rules and limits
- New types only. Never put an existing type's row in the ZIP (an FSM import merges by key and would update it).
- No delete through this route; a test type stays. Keep it disabled.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_ET1` (disabled) -> FSM ProcessId 4489827, Succeeded 1/1; compare PASS (`added_prefix_rows=2`, 0 changed);
REST encumbranceTypesLOV returned it.
