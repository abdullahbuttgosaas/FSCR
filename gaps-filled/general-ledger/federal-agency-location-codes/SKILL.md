# Manage Agency Location Codes (ORA_FV_MANAGE_AGENCY_LOCATION_CODES) - FSM CSV

## What it is and when to use
U.S. Federal Financials keeps a list of Agency Location Codes (ALC): the Treasury code of an agency office, with a name,
an agency type (Internal / Trading Partner) and a disbursing type (Treasury / Non-Treasury Disbursing Office). Use this
skill to create a NEW agency location code through this task's FSM CSV import. It never updates an existing code.

Status: NOT LOADED in the live test. VERIFIED: the import reaches the row validation and refuses any code longer than
**8 characters** (`FND_CMN_VALUE_EXCEED_MAX_ATTB`). A test naming rule that needs a longer prefix (for example a
12-character tester prefix) cannot be met by this task; a full successful load is therefore GUESS until it is run with
a code of 8 characters or less that your naming rule allows.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Agency Location Codes" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<ALC>` | new agency location code, **at most 8 characters** (VERIFIED limit). Real ALCs are 8 digits; GUESS whether letters are accepted | `99990001` |
| `<ALC_NAME>` | display name of the code | `Test office one` |
| `<AGENCY_TYPE>` | code of lookup `ORA_FV_AGENCY_TYPE`: `I` Internal, `T` Trading Partner (VERIFIED by REST) | `I` |
| `<DISB_TYPE>` | code of lookup `ORA_FV_DISBURSING_TYPE`: `TDO` Treasury, `NTDO` Non-Treasury Disbursing Office (VERIFIED by REST) | `NTDO` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before`, `<RUN>/after`). The export
file name holds the environment name: never share it. REST answers hold server addresses and user names: show only the
fields you need (`grep -E '"count"|"LookupCode"|"Meaning"'`).

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The agency type and disbursing type codes exist (read-only):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups/ORA_FV_AGENCY_TYPE/child/lookupCodes --query "fields=LookupCode,Meaning,EnabledFlag" --token-cache auto --no-open-browser`
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups/ORA_FV_DISBURSING_TYPE/child/lookupCodes --query "fields=LookupCode,Meaning,EnabledFlag" --token-cache auto --no-open-browser`
   VERIFIED: `"count": 2` each (I/T and NTDO/TDO).
2. U.S. Federal Financials is in use on the environment. GUESS: if federal options are not set up, the import may refuse
   the row; do not set up federal options for a test (they are environment-wide). In the live test the refusal came from
   the length check, so it is not known whether a missing federal setup would also block the load.
3. The code is free: the export (below) does not list `<ALC>`. No REST resource for agency location codes was found
   (GUESS: none is published), so the export is the only read-back.
4. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_AGENCY_LOCATION_CODES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
File (VERIFIED): `ORA_FV_AGENCY_LOCATIONS.csv` with columns `AgencyLocationCode, AgencyLocationName, Attribute1..15,
AttributeNumber1..5, AttributeDate1..5, AttributeCategory, AgencyTypeCode, DisbursingTypeCode`. On a site without
federal data it has 0 rows (VERIFIED). There is no enabled/inactive flag column.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <ALC>` -> no `row:` line.
Also check the length: `<ALC>` must be 8 characters or less.

## Build rows (JSON)
`<RUN>/rows.json` (written from the export columns; the export had no row to copy):
```json
{"ORA_FV_AGENCY_LOCATIONS.csv": [{"AgencyLocationCode": "<ALC>", "AgencyLocationName": "<ALC_NAME>", "AgencyTypeCode": "<AGENCY_TYPE>", "DisbursingTypeCode": "<DISB_TYPE>"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <ALC_PREFIX> --stamp-now --max-len 8 --out <RUN>/<ALC>.zip`
(`<ALC_PREFIX>` = the start every new code must have under your naming rule.)
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<ALC>.zip --match <ALC>` shows one `row:`.
GUESS: these four columns are the required ones; if Oracle answers JBO-27014 "Attribute X ... is required", add X and
retry with a new code.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<ALC>.zip --project-root <PROJECT_ROOT> --task-name "Manage Agency Location Codes" --run-dir <RUN>/import`
No typing needed. Expected (GUESS): status contains `Succeeded` (written with an icon), 1 loaded, 0 failed. Keep
`fsm_process_id`. Never import the same ZIP twice; on a refusal read `log_messages` in `<RUN>/import/import_result.json`
(a refused row creates nothing, VERIFIED by a new export).
VERIFIED refusal with a 15-character code: `Failed`, 0 loaded, 1 failed, business object "Federal Agency Location Codes",
detail object `AgencyLocationsVO`, message `FND_CMN_VALUE_EXCEED_MAX_ATTB`: too many characters for attribute
AgencyLocationCode, up to 8.

## Read back
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_AGENCY_LOCATION_CODES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <ALC_PREFIX>`
Expected after a load (GUESS): `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
After a refused load (VERIFIED): `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.

## Rules and limits
- `AgencyLocationCode`: at most 8 characters (VERIFIED). A long test prefix does not fit; do not shorten or invent codes
  outside your naming rule; ask the owner of the rule for an allowed short code.
- New codes only; never put an existing code's row in the ZIP (merge by key = update). No delete/disable flag exists, so a
  test code stays in the list: use an obviously test name.
- U.S. Federal options are environment-wide: never change them for a test.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 `FSCRT_SS_GF_AL1` (15 characters), agency type `I`, disbursing type `NTDO` -> ProcessId 4503346, Failed 0/1:
`FND_CMN_VALUE_EXCEED_MAX_ATTB` (AgencyLocationCode up to 8 characters). New export: nothing added, nothing changed
(`added_prefix_rows=0 removed_or_changed_existing_rows=0`). Loading stopped there because the test prefix (12 characters)
cannot fit 8.
