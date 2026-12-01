# Manage Joint Venture Periodic Adjustment Factors in Spreadsheet (ORA_FIN_JV_PERIODIC_ADJUSTMENT_FACTORS) - FSM CSV

## What it is and when to use
This task is the spreadsheet entry point for the same Joint Venture Management object as "Manage Joint Venture Periodic
Adjustment Factors" (see `../jv-periodic-adjustment-factors/SKILL.md` for background): a named factor with dated
percentage values used to adjust overhead rates. Use this skill to create a NEW factor (header, US translation, one dated
value) through THIS task's FSM CSV import. It never updates an existing factor.

Status of this skill: task code, task name, import route, file names, columns and status codes are VERIFIED. The load
was NOT proven: Oracle refused the row with `JV_OH_FEATURE_DISABLED` ("The Joint Venture Overhead feature must be
enabled to use this functionality") on an environment where Joint Venture Management and its Overhead feature are not
enabled. Rows are GUESS until a run with the feature enabled reports `Succeeded`.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Joint Venture Periodic Adjustment Factors in Spreadsheet" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<FACTOR>` | new factor name, upper case, letters/digits/underscore (15 characters accepted by the package build; Oracle's maximum not seen) | `MYCO_AF2` |
| `<FACTOR_DESC>` | description | `Test adjustment factor` |
| `<START>` | value start date, `YYYY/MM/DD` | `2026/12/01` |
| `<PCT>` | value percentage (number) | `5` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.

## Run notes
- `mkdir -p <RUN>` first. One export ZIP per folder (`<RUN>/before`, `<RUN>/after`).
- The export ZIP file name holds the environment name: never share it.
- REST answers and REST error lines hold server addresses and user names: filter, e.g. `| grep -E '"count"|"Factor"'`.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Joint Venture Management with the **Joint Venture Overhead** feature enabled. Without it every row is refused with
   `JV_OH_FEATURE_DISABLED` (VERIFIED through this task too). Environment-wide opt-in: never change it to test; ask the
   environment owner. Joint venture system options may also be needed (GUESS; not reached).
2. Status codes (read-only, VERIFIED: `ORA_JV_ACTIVE`, `ORA_JV_EDITING`, `ORA_JV_INACTIVE`):
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/ORA_JV_ADJ_FACTOR_STATUS/child/lookupCodes" --query "fields=LookupCode,Meaning,EnabledFlag" --token-cache auto --no-open-browser | grep -E '"count"|"LookupCode"|"Meaning"'`
3. The name is free: `python3 <REST> /fscmRestApi/resources/11.13.18.05/jointVenturePeriodicAdjustmentFactors --query "limit=500" --token-cache auto --no-open-browser | grep -E '"count"|"Factor"'`
   (resource VERIFIED by GET; field name GUESS).
4. Import route: an FSCR project with an active, bound Run Book that holds THIS task name.

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_PERIODIC_ADJUSTMENT_FACTORS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED, same as the sister task): `ORA_JV_PERIODIC_ADJ_FACTOR.csv`, `ORA_JV_PERIODIC_ADJ_FACTOR_TRANSLATION.csv`,
`ORA_JV_ADJ_FACTOR_VALUE.csv`, metadata XML (never print it).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <FACTOR>` -> 0 matching rows.

## Build rows (JSON, written in full)
`<RUN>/rows.json` (GUESS until a load succeeds; columns VERIFIED):
```json
{"ORA_JV_PERIODIC_ADJ_FACTOR.csv": [{"Factor": "<FACTOR>", "FactorDescription": "<FACTOR_DESC>", "FactorStatusCode": "ORA_JV_INACTIVE", "FactorStatus": "Inactive"}],
 "ORA_JV_PERIODIC_ADJ_FACTOR_TRANSLATION.csv": [{"ORA_JV_PERIODIC_ADJ_FACTOR.Factor": "<FACTOR>", "Factor": "<FACTOR>", "FactorDescription": "<FACTOR_DESC>", "Language": "US", "SourceLang": "US"}],
 "ORA_JV_ADJ_FACTOR_VALUE.csv": [{"ORA_JV_PERIODIC_ADJ_FACTOR.Factor": "<FACTOR>", "ValueStartDate": "<START>", "ValuePercentage": "<PCT>", "ValueApplied": "N"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <FACTOR> --stamp-now --out <RUN>/<FACTOR>.zip`

## Import
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<FACTOR>.zip --match <FACTOR>` (one `row:` per CSV).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<FACTOR>.zip --project-root <PROJECT_ROOT> --task-name "Manage Joint Venture Periodic Adjustment Factors in Spreadsheet" --run-dir <RUN>/import`
Expected with the feature enabled (GUESS): status contains `Succeeded` (with an icon), 1 loaded, 0 failed. Keep `fsm_process_id`.
Seen without the feature (VERIFIED): `Failed`, 1 failed, `JV_OH_FEATURE_DISABLED`, nothing created. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_PERIODIC_ADJUSTMENT_FACTORS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <FACTOR>`
   Expected after success (GUESS): `SUMMARY added_prefix_rows=3 removed_or_changed_existing_rows=0 -> PASS`.
   After a refusal (VERIFIED): `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
3. REST GET of `jointVenturePeriodicAdjustmentFactors` (as in Prerequisite 3) lists `<FACTOR>` (GUESS).

## Rules and limits
- New factors only; never re-send an existing factor (merge by key = update). No PATCH, no DELETE.
- Use `ORA_JV_INACTIVE` for test records.
- Never enable the Joint Venture Overhead feature or create joint venture system options just to test.
- Name length: 15 characters passed the package build; Oracle's maximum not reached.

## Worked example
Try 1 `FSCRT_SS_GF_AF2` (Inactive, value 2026/12/01, 5 %, applied N) -> ProcessId 4503411, Failed 0/1,
`JV_OH_FEATURE_DISABLED`; compare `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`; REST count 0.
