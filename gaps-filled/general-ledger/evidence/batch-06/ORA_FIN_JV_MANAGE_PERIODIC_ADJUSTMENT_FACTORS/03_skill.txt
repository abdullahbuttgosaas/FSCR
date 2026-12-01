# Manage Joint Venture Periodic Adjustment Factors (ORA_FIN_JV_MANAGE_PERIODIC_ADJUSTMENT_FACTORS) - FSM CSV

## What it is and when to use
A periodic adjustment factor is a named Joint Venture Management (overhead) object that holds dated percentage values
used to adjust overhead rates over time. Use this skill to create a NEW factor (header, US translation and one dated value)
through this task's FSM CSV import. It never updates an existing factor.

Status of this skill: the import route, file names, columns and status codes are VERIFIED. The load itself was NOT
proven: Oracle refused the row with `JV_OH_FEATURE_DISABLED` ("The Joint Venture Overhead feature must be enabled to
use this functionality") on an environment where Joint Venture Management and its Overhead feature are not enabled.
Rows below are therefore GUESS until a run on an environment with the feature enabled reports `Succeeded`.

The sister task "Manage Joint Venture Periodic Adjustment Factors in Spreadsheet" (ORA_FIN_JV_PERIODIC_ADJUSTMENT_FACTORS)
uses the same business object and files: see `../jv-periodic-adjustment-factors-spreadsheet/SKILL.md`.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Joint Venture Periodic Adjustment Factors" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<FACTOR>` | new factor name, upper case, letters/digits/underscore (15 characters accepted by the package build; Oracle's maximum not seen) | `MYCO_AF1` |
| `<FACTOR_DESC>` | description | `Test adjustment factor` |
| `<START>` | value start date, format `YYYY/MM/DD` (FSM CSV date format, VERIFIED in other exports) | `2026/12/01` |
| `<PCT>` | value percentage (number) | `5` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.

## Run notes
- First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before`, `<RUN>/after`).
- The export ZIP file name holds the environment name: never share it or paste it anywhere.
- REST answers (and REST error lines) hold server addresses and user names: show only the fields you need, e.g.
  `| grep -E '"count"|"LookupCode"|"Meaning"'`.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Joint Venture Management with the **Joint Venture Overhead** feature must be enabled (opted in) on the environment.
   Without it every row is refused with `JV_OH_FEATURE_DISABLED` (VERIFIED). This is an environment-wide opt-in that
   other people's work depends on: do not change it yourself; ask the environment owner. Joint venture system options
   may also be needed (GUESS; not reached).
2. Status codes, read-only (lookup `ORA_JV_ADJ_FACTOR_STATUS`):
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/ORA_JV_ADJ_FACTOR_STATUS/child/lookupCodes" --query "fields=LookupCode,Meaning,EnabledFlag" --token-cache auto --no-open-browser | grep -E '"count"|"LookupCode"|"Meaning"'`
   VERIFIED: `ORA_JV_ACTIVE` (Active), `ORA_JV_EDITING` (Editing), `ORA_JV_INACTIVE` (Inactive). Use `ORA_JV_INACTIVE`
   for a test record.
3. The name is free (REST resource exists, VERIFIED with GET):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/jointVenturePeriodicAdjustmentFactors --query "limit=500" --token-cache auto --no-open-browser | grep -E '"count"|"Factor"'`
   -> `<FACTOR>` is not listed. (Field name in REST is GUESS; the GET answered `"count": 0` on an empty environment.)
4. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_MANAGE_PERIODIC_ADJUSTMENT_FACTORS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED): `ORA_JV_PERIODIC_ADJ_FACTOR.csv` (Factor, FactorDescription, FactorStatusCode, FactorStatus, DFF
columns), `ORA_JV_PERIODIC_ADJ_FACTOR_TRANSLATION.csv` (ORA_JV_PERIODIC_ADJ_FACTOR.Factor, Factor, FactorDescription,
Language, SourceLang), `ORA_JV_ADJ_FACTOR_VALUE.csv` (ORA_JV_PERIODIC_ADJ_FACTOR.Factor, ValueStartDate,
ValuePercentage, ValueApplied, DFF columns), plus the metadata XML (never print it). Often 0 rows each.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <FACTOR>` -> 0 matching rows
in every CSV. If the factor exists, pick a new name (never re-send an existing factor: merge by key = update).

## Build rows (JSON, written in full)
`<RUN>/rows.json` (GUESS until a load succeeds; columns VERIFIED):
```json
{"ORA_JV_PERIODIC_ADJ_FACTOR.csv": [{"Factor": "<FACTOR>", "FactorDescription": "<FACTOR_DESC>", "FactorStatusCode": "ORA_JV_INACTIVE", "FactorStatus": "Inactive"}],
 "ORA_JV_PERIODIC_ADJ_FACTOR_TRANSLATION.csv": [{"ORA_JV_PERIODIC_ADJ_FACTOR.Factor": "<FACTOR>", "Factor": "<FACTOR>", "FactorDescription": "<FACTOR_DESC>", "Language": "US", "SourceLang": "US"}],
 "ORA_JV_ADJ_FACTOR_VALUE.csv": [{"ORA_JV_PERIODIC_ADJ_FACTOR.Factor": "<FACTOR>", "ValueStartDate": "<START>", "ValuePercentage": "<PCT>", "ValueApplied": "N"}]}
```
`ValueApplied` = `N` (value not yet applied) is a GUESS for a Y/N flag.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <FACTOR> --stamp-now --out <RUN>/<FACTOR>.zip`
(VERIFIED: builds, 1 row per CSV.)

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<FACTOR>.zip --match <FACTOR>` shows one `row:` per CSV.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<FACTOR>.zip --project-root <PROJECT_ROOT> --task-name "Manage Joint Venture Periodic Adjustment Factors" --run-dir <RUN>/import`
Expected with the feature enabled (GUESS): status contains `Succeeded` (written with an icon), 1 loaded, 0 failed
(Oracle counts one Periodic Adjustment Factor object). Keep `fsm_process_id`.
Seen without the feature (VERIFIED): status `Failed`, 1 failed, log `Message Code: JV_OH_FEATURE_DISABLED`; nothing is
created. Never import the same ZIP twice; on a refusal read `log_messages` in `<RUN>/import/import_result.json`.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_MANAGE_PERIODIC_ADJUSTMENT_FACTORS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <FACTOR>`
   Expected after a successful load (GUESS): `SUMMARY added_prefix_rows=3 removed_or_changed_existing_rows=0 -> PASS`
   (header, translation, value). After a refused load (VERIFIED): `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
3. REST: `python3 <REST> /fscmRestApi/resources/11.13.18.05/jointVenturePeriodicAdjustmentFactors --query "limit=500" --token-cache auto --no-open-browser | grep -E '"count"|"Factor"'` -> lists `<FACTOR>` (GUESS).

## Rules and limits
- New factors only; never put an existing factor's row in the ZIP (merge by key = update). No PATCH, no DELETE.
- Use status `ORA_JV_INACTIVE` for test records.
- Never enable the Joint Venture Overhead feature or create joint venture system options just to test: environment-wide.
- Name length: 15 characters passed the package build; Oracle's maximum was not reached (refused earlier by the feature check).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 `FSCRT_SS_GF_AF1` (Inactive, value 2026/12/01, 5 %, applied N) -> ProcessId 4503384, Failed 0/1,
`JV_OH_FEATURE_DISABLED`; compare `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`; REST count 0.
No further tries: the cause is the environment feature, not the row.
