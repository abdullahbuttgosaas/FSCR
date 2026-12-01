# Manage Operational Measure Types in Spreadsheet (ORA_FIN_JV_OPERATIONAL_MEASURE_TYPES) - FSM CSV import

## What it is and when to use
The spreadsheet task for Joint Venture Management operational measure types. In Oracle it opens an ADFdi workbook; in
FSM it carries the same business object (Operational Measure Type) and the same CSV files as the task
"Manage Operational Measure Types" (ORA_FIN_JV_MANAGE_MEASURE_TYPES, see `../jv-operational-measure-types/SKILL.md`).
Use this skill to create a NEW measure type through the task name "Manage Operational Measure Types in Spreadsheet".
It never updates an existing type.

Status: NOT LOADED on the test environment. The import through this task name reached Oracle and was refused with
`JV-6165262 The Joint Venture Management functional area must be enabled to use this functionality.` (VERIFIED).
Enabling that functional area is an environment-wide change, so it was not done. The success result is a GUESS.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PROJECT>` | task-routed FSCR Data Loader project folder (Run Book) | `project/<your-project>` |
| `<MT_CODE>` | new measure type short name, upper case, letters/digits/underscore (15 characters accepted by the build; Oracle limit not seen) | `MYCO_MT2` |
| `<MT_NAME>` / `<MT_DESC>` | display name and description | `Test measure` |
| `<UOM>` | code from lookup `ORA_JV_UNIT_OF_MEASURE` | `ORA_JV_UNITS` |
| `<VALUE_TYPE>` | code from lookup `ORA_JV_MEASURE_VALUE_TYPE` | `ORA_JV_NUMBER` |
| `<PREFIX>` | your test prefix, held by every new code | |

## Run notes
- Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python` with `PYTHONUTF8=1`).
  `<REST>` = `core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`, `<GF>` = `gaps-filled/common-features/scripts`.
- `mkdir -p <RUN>/before <RUN>/after <RUN>/import`. One export ZIP per folder. Use a run folder of its own, not the one
  of the other measure type task.
- The export ZIP file name holds the environment name: never share it. Never print the export metadata XML.
- REST answers hold `links[].href` (server address) and `CreatedBy` (user names): grep only the fields you need.

## Sign-in
If a cached token works (`--token-cache auto`; the REST reads below do not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login).

## Prerequisites
1. Joint Venture Management functional area enabled (Setup and Maintenance > Offerings > Financials > Opt In).
   Without it every row fails with `JV-6165262` (VERIFIED). Environment-wide: do not switch it on for a test.
2. Unit of measure codes (read-only):
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/ORA_JV_UNIT_OF_MEASURE/child/lookupCodes" --query "fields=LookupCode,Meaning,EnabledFlag" --token-cache auto --no-open-browser | grep -E '"count"|"LookupCode"|"Meaning"'`
   VERIFIED: `ORA_JV_UNITS` (Units), `ORA_JV_HOURS` (Hours).
3. Value type codes (read-only): same command with `ORA_JV_MEASURE_VALUE_TYPE`.
   VERIFIED: `ORA_JV_NUMBER` (Number), `ORA_JV_PERCENT` (Percent).
4. A task-routed Data Loader project `<PROJECT>` (Run Book) with your prefix.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_OPERATIONAL_MEASURE_TYPES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files: `ORA_JV_OPERATIONAL_MEASURE_TYPE.csv` and `ORA_JV_OPERATIONAL_MEASURE_TYPE_TRANSLATION.csv` (VERIFIED; same
headers as the other task; both may be empty).

## Name check (right after the export)
`python3 <GF>/inspect_export.py --match <MT_CODE> <RUN>/before/*.zip` must show 0 rows in both files; otherwise pick
another code.

## Build rows (JSON)
Save `<RUN>/rows.json` (only your new rows; columns VERIFIED against this task's export header):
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
Build from THIS task's export (its metadata XML belongs to this task). The lookup type and `N` flags are GUESS.

## Import (once per ZIP)
`python3 <GF>/gf_import.py --zip <RUN>/import/mt.zip --project-root <PROJECT> --task-name "Manage Operational Measure Types in Spreadsheet" --run-dir <RUN>/import`
Expected on success (GUESS): `"status": "<icon> Succeeded", "total": "1", "loaded": "1", "failed": "0"` and an
`fsm_process_id`. Match the word `Succeeded`.
Seen live (VERIFIED, functional area off): preflight ok, task hook preview approved, upload accepted, then
`"status": "<icon> Failed", "loaded": "0", "failed": "1"`, log `JBO-27023 ... JV_FEATURE_DISABLED: JV-6165262 The Joint
Venture Management functional area must be enabled to use this functionality.` Nothing is created. Never run the same
ZIP twice; after a dropped connection wait 2 minutes and use `--resume-id <UCMFA...>` or a new export.

## Read back
1. Export again to `<RUN>/after` (same command as Export).
2. `python3 <GF>/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   Expected after a successful load (GUESS): `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`.
   After the refused load (VERIFIED): `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.

## Rules and limits
- New measure types only, every code holds your prefix; never put an existing row in the ZIP.
- A type made through either task is the same record: use a different code per task.
- Do not enable the Joint Venture Management functional area or create joint venture system options for a test.
- `UnitOfMeasureCode` / `MeasureValueTypeCode` are lookup codes, not meanings. No enabled flag exists in the CSV.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_MT2` (`ORA_JV_UNITS`, `ORA_JV_NUMBER`) -> Data Loader `UCMFA04586584`, FSM ProcessId `4503407`, Failed:
`JV-6165262`. Compare `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`. Result: UNSAFE to complete
without an environment-wide opt-in.
