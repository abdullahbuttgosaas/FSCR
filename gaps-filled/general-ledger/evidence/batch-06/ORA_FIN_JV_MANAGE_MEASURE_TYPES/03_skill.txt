# Manage Operational Measure Types (ORA_FIN_JV_MANAGE_MEASURE_TYPES) - FSM CSV import

## What it is and when to use
An operational measure type is a stand-alone Joint Venture Management code (for example "barrels produced" or
"hours worked") with a unit of measure and a value type (number or percent). Joint venture operational measures are
later recorded against such a type. Use this skill to create a NEW measure type through the FSM task
"Manage Operational Measure Types" (Data Loader, task-routed). It never updates an existing type.

Status: NOT LOADED on the test environment. The import reached Oracle and was refused with
`JV-6165262 The Joint Venture Management functional area must be enabled to use this functionality.` (VERIFIED).
Enabling that functional area (Offerings > Opt-in) is an environment-wide change, so it was not done. The build and
import steps below ran live up to that refusal (VERIFIED); the success result is a GUESS until a run on an environment
where Joint Venture Management is enabled.

The same object is also loaded by the task "Manage Operational Measure Types in Spreadsheet"
(ORA_FIN_JV_OPERATIONAL_MEASURE_TYPES); see `../jv-operational-measure-types-spreadsheet/SKILL.md`.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PROJECT>` | task-routed FSCR Data Loader project folder (Run Book) | `project/<your-project>` |
| `<MT_CODE>` | new measure type short name, upper case, letters/digits/underscore (15 characters accepted by the build; Oracle limit not seen) | `MYCO_MT1` |
| `<MT_NAME>` / `<MT_DESC>` | display name and description | `Test measure` |
| `<UOM>` | unit of measure code from lookup `ORA_JV_UNIT_OF_MEASURE` | `ORA_JV_UNITS` |
| `<VALUE_TYPE>` | value type code from lookup `ORA_JV_MEASURE_VALUE_TYPE` | `ORA_JV_NUMBER` |
| `<PREFIX>` | your test prefix, held by every new code | |

## Run notes
- Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python` with `PYTHONUTF8=1`).
  `<REST>` = `core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`, `<GF>` = `gaps-filled/common-features/scripts`.
- `mkdir -p <RUN>/before <RUN>/after <RUN>/import`. One export ZIP per folder.
- The export ZIP file name holds the environment name: never share it. Never print the export metadata XML.
- REST answers hold `links[].href` (server address) and `CreatedBy` (user names): grep only the fields you need.

## Sign-in
If a cached token works (`--token-cache auto`; the REST reads below do not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login).

## Prerequisites
1. Joint Venture Management functional area enabled (Setup and Maintenance > Offerings > Financials > Opt In).
   Without it every row fails with `JV-6165262` (VERIFIED). This is environment-wide: do not switch it on for a test;
   ask the environment owner. No joint venture system options are needed by the row itself (GUESS: Oracle refused on
   the functional area first, so other checks were not reached).
2. Unit of measure codes (read-only):
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/ORA_JV_UNIT_OF_MEASURE/child/lookupCodes" --query "fields=LookupCode,Meaning,EnabledFlag" --token-cache auto --no-open-browser | grep -E '"count"|"LookupCode"|"Meaning"'`
   VERIFIED values: `ORA_JV_UNITS` (Units), `ORA_JV_HOURS` (Hours).
3. Value type codes (read-only): same command with `ORA_JV_MEASURE_VALUE_TYPE`.
   VERIFIED values: `ORA_JV_NUMBER` (Number), `ORA_JV_PERCENT` (Percent).
   (Find the lists with `--query "q=LookupType LIKE 'ORA_JV%MEAS%'"` on `standardLookups`.)
4. A task-routed Data Loader project `<PROJECT>` (Run Book) with your prefix.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_MANAGE_MEASURE_TYPES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files: `ORA_JV_OPERATIONAL_MEASURE_TYPE.csv` and `ORA_JV_OPERATIONAL_MEASURE_TYPE_TRANSLATION.csv` (VERIFIED; both may be
empty, so there may be no working row to copy).

## Name check (right after the export)
`python3 <GF>/inspect_export.py --match <MT_CODE> <RUN>/before/*.zip` must show 0 rows in both files. If the code is
there, pick another one (an import with an existing key updates that record).

## Build rows (JSON)
Save `<RUN>/rows.json` (only your new rows; columns VERIFIED against the export header):
```json
{"ORA_JV_OPERATIONAL_MEASURE_TYPE.csv": [{"MeasureTypeShortName": "<MT_CODE>", "MeasureTypeName": "<MT_NAME>",
   "MeasureTypeDescription": "<MT_DESC>", "UnitOfMeasureCode": "<UOM>", "MeasureValueTypeCode": "<VALUE_TYPE>",
   "MeasureValueTypeLookupType": "ORA_JV_MEASURE_VALUE_TYPE", "IncludePrimarySegmentFlag": "N", "IncludeReferenceFlag": "N"}],
 "ORA_JV_OPERATIONAL_MEASURE_TYPE_TRANSLATION.csv": [{"ORA_JV_OPERATIONAL_MEASURE_TYPE.MeasureTypeShortName": "<MT_CODE>",
   "Language": "US", "MeasureTypeName": "<MT_NAME>", "MeasureTypeDescription": "<MT_DESC>", "SourceLang": "US"}]}
```
`python3 <GF>/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/import/mt.zip --stamp-now`
Expected: `WROTE ... ORA_JV_OPERATIONAL_MEASURE_TYPE.csv=1 rows, ORA_JV_OPERATIONAL_MEASURE_TYPE_TRANSLATION.csv=1 rows`.
Check: `python3 <GF>/inspect_export.py --match <PREFIX> <RUN>/import/mt.zip` shows exactly your 2 rows.
`MeasureValueTypeLookupType` = `ORA_JV_MEASURE_VALUE_TYPE` and the flag values `N` are GUESS (not validated by Oracle yet).

## Import (once per ZIP)
`python3 <GF>/gf_import.py --zip <RUN>/import/mt.zip --project-root <PROJECT> --task-name "Manage Operational Measure Types" --run-dir <RUN>/import`
Expected on success (GUESS): `result: {... "status": "<icon> Succeeded", "total": "1", "loaded": "1", "failed": "0", "fsm_process_id": "<id>"}`.
Match the word `Succeeded`; the status starts with an icon.
Seen live (VERIFIED, functional area off): `"status": "<icon> Failed", "loaded": "0", "failed": "1"` and the log
`JBO-27023 ... JV_FEATURE_DISABLED: JV-6165262 The Joint Venture Management functional area must be enabled to use this functionality.`
A refused row creates nothing (VERIFIED by the read back). Never run the same ZIP twice; if the connection drops after the
upload, wait 2 minutes and use `--resume-id <UCMFA...>` or a new export.

## Read back
1. Export again to `<RUN>/after` (same command as Export).
2. `python3 <GF>/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   Expected after a successful load (GUESS): `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`
   (type row and its translation row).
   After the refused load (VERIFIED): `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
3. No public REST resource for measure types was used (none checked); the export is the proof.

## Rules and limits
- New measure types only, every code holds your prefix; never put an existing row in the ZIP (the import merges by key).
- Do not enable the Joint Venture Management functional area or create joint venture system options for a test: both
  are environment-wide.
- `UnitOfMeasureCode` and `MeasureValueTypeCode` must be lookup codes (not meanings) from the lists in Prerequisites.
- Measure types have no enabled/disabled flag in the CSV.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_MT1` (`ORA_JV_UNITS`, `ORA_JV_NUMBER`) -> Data Loader `UCMFA04586565`, FSM ProcessId `4503378`, Failed:
`JV-6165262` (functional area not enabled). Compare `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
Result: UNSAFE to complete without an environment-wide opt-in.
