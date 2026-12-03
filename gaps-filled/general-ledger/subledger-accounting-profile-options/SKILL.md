# Manage Subledger Accounting Profile Options (XLA_MANAGE_SUBLEDGER_ACCOUNTING_PROFILE_OPTIONS) - FSM CSV

## What it is and when to use
Profile options are named settings of an application (here Subledger Accounting, application 602 = XLA) with the levels where a value
may be set (PRODUCT, SITE, USER). Use this skill to create a NEW profile option definition with its level rows through
this task's FSM CSV import. VERIFIED: the import loaded a new definition (1 option + 3 level rows) and the task export
lists it afterwards (compare PASS). It never sets a value: setting a value on an existing option changes how the
application behaves for other people and is out of scope. Never put an existing option's row in the ZIP.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Subledger Accounting Profile Options" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new profile option code, upper case, letters/digits/underscore (VERIFIED: 15 and 16 characters loaded; the field limit was not reached) | `MYCO_XLA_OPT1` |
| `<NAME>` | display name (UserProfileOptionName) | `<CODE> test option` (keep your test prefix) |
| `<DESC>` | description | `Test option, read by no code` |
| `<XLA_MODULE>` | ModuleId of the Subledger Accounting application; copy it from an Oracle-shipped 602 option row of the export (Prerequisite 1) | |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>/before <RUN>/after`. One export ZIP per folder: start with EMPTY `before/` and `after/` folders, because the commands use `<RUN>/before/*.zip` and an older ZIP would break them. Wrap exports and the import in `timeout 600`. The export file name holds
the environment name: never share it. REST answers hold server addresses and user names: show only the fields you need.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. `<XLA_MODULE>`: after the export below, run
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match XLA_OTE_OLA_PROCS`
   and copy `ModuleId` from the `FND_APP_PROFILE_OPTION.csv` row (ApplicationId 602). VERIFIED that this module id loads. `inspect_export.py` already shows `<hidden>` for CreatedBy/LastUpdatedBy values, so do not grep those column names away (that drops every line); just read the `ModuleId` field of that row.
2. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_ACCOUNTING_PROFILE_OPTIONS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED): `FND_APP_PROFILE_OPTION.csv` (definitions), `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv` (3 rows per option:
PRODUCT, SITE, USER), `FND_APP_PROFILE_VALUE.csv` (values of Oracle options at SITE: leave them out of the ZIP).

## Name check (right after the export)
The shared environment may already hold other testers' options (VERIFIED: several test options were in the export); that is normal, do not touch them.
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` -> no `row:` lines.
(The REST resource `profileValues` cannot prove a code is free; see Read back.)

## Build rows (JSON)
`<RUN>/rows.json` (same shape as a working General Ledger test option, with application 602 and the XLA module id; VERIFIED):
```json
{"FND_APP_PROFILE_OPTION.csv": [{"ProfileOptionName": "<CODE>", "ApplicationId": "602", "ModuleId": "<XLA_MODULE>", "Description": "<DESC>", "SqlValidation": "", "StartDateActive": "2026/01/01", "EndDateActive": "", "UserProfileOptionName": "<NAME>"}],
 "ORA_FND_APP_PROFILE_OPTION_LEVEL.csv": [
  {"FND_APP_PROFILE_OPTION.ProfileOptionName": "<CODE>", "FND_APP_PROFILE_OPTION.ApplicationId": "602", "LevelName": "PRODUCT", "UpdateableFlag": "N", "EnabledFlag": "N"},
  {"FND_APP_PROFILE_OPTION.ProfileOptionName": "<CODE>", "FND_APP_PROFILE_OPTION.ApplicationId": "602", "LevelName": "SITE", "UpdateableFlag": "Y", "EnabledFlag": "Y"},
  {"FND_APP_PROFILE_OPTION.ProfileOptionName": "<CODE>", "FND_APP_PROFILE_OPTION.ApplicationId": "602", "LevelName": "USER", "UpdateableFlag": "N", "EnabledFlag": "N"}]}
```
Dates are `YYYY/MM/DD`. No `SqlValidation` = free-text value. No row in `FND_APP_PROFILE_VALUE.csv` (no value is set).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` -> 1 `row:` in
`FND_APP_PROFILE_OPTION.csv`, 3 in `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv`, nothing else.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Subledger Accounting Profile Options" --run-dir <RUN>/import`
Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0; log "Detail Object:
ProfileOptionSD.xml ... A total of 4 rows were processed. 0 rows of them failed". About 2 minutes. Keep `fsm_process_id`.
Never import the same ZIP twice; on a refusal read `log_messages` in `<RUN>/import/import_result.json`.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_ACCOUNTING_PROFILE_OPTIONS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   -> expected SUMMARY line: `SUMMARY added_prefix_rows=4 removed_or_changed_existing_rows=0 -> PASS` (FND_APP_PROFILE_OPTION.csv +1, ORA_FND_APP_PROFILE_OPTION_LEVEL.csv +3; FND_APP_PROFILE_VALUE.csv is not listed by the compare because it gets no row) (VERIFIED)
3. Information only, NOT a read-back (skip it if you like). REST read-only: `python3 <REST> /fscmRestApi/resources/11.13.18.05/profileValues --query "q=ProfileOptionName='<CODE>'" --token-cache auto --no-open-browser`
   answers (HTTP 200) but returns `"count": 0` for the new option, and also for Oracle options that DO hold a SITE value
   in the export (VERIFIED with a Subledger Accounting option holding SITE value 2). So this resource does not read profile
   definitions or site values back by name; use the compare. The attribute is `ProfileOptionName`:
   `q=ProfileOptionCode=...` is refused with HTTP 400 (VERIFIED).

## Rules and limits
- New definitions only; an FSM import merges by key (ProfileOptionName + ApplicationId) = update of an existing option.
- Never add a value row for an existing option. GUESS: a SITE value on your own new option is harmless (nobody reads it),
  but it is not needed and was not tested.
- Only SITE is enabled at definition level (copied shape); PRODUCT and USER are off.
- Removing a test definition is not possible by this import (no delete); leave it, it is read by no code.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_XP1` (application 602) -> ProcessId 4509766, Succeeded 1/1 (4 rows processed); compare
added_prefix_rows=4, removed_or_changed_existing_rows=0 -> PASS. REST profileValues: count 0 (FAILED as proof).
