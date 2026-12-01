# Manage General Ledger Encumbrance Carry Forward Rules (ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES) - FSM CSV

## What it is and when to use
An encumbrance carry forward rule names a set of accounts (for one chart of accounts) whose open encumbrances the
year-end carry forward process moves into the next year. Use this skill to create a NEW rule (the rule header) through
the FSM setup task CSV import. It never updates an existing rule or the chart of accounts. Header: VERIFIED (loaded and read back live).
Account filter lines: GUESS (not loaded; see "Account filter lines").

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage General Ledger Encumbrance Carry Forward Rules" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root (exports hold user names) | |
| `<CODE>` | new rule name, letters/digits/underscore (15 characters loaded fine; limit not checked) | `MYCO_CF_OPEX` |
| `<DESC>` | description, plain text | `Carry forward operating expense encumbrances` |
| `<COA>` | the chart of accounts structure instance code; read it live (Prerequisite 1) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`
(one ZIP per folder; written `<RUN>/before/*.zip` below). The export command prints that name too: never share it.
REST answers hold server addresses and user names: show only the fields you need (e.g. `grep -E '"count"|"StructureInstanceCode"|"Name"'`).

## Sign-in
If a cached token still works (`--token-cache auto`; the REST reads below do not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(own login). About one hour; on 401/403 sign in again.

## Prerequisites
1. The chart of accounts exists. Find it from the ledger that uses it (read-only):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/ledgersLOV --query "q=Name='<LEDGER NAME>'" --token-cache auto --no-open-browser`
   gives `ChartOfAccountsId`; then
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/chartOfAccountsLOV --query "q=StructureInstanceId=<ChartOfAccountsId>" --token-cache auto --no-open-browser`
   gives `StructureInstanceCode` = `<COA>` (`"count": 1`). VERIFIED. The rule only points to the chart; nothing in it changes.
2. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files: `ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES.csv` (rule header) and `ORA_GL_ENCUMBRANCE_CARRY_FWD_ACC_RULES.csv`
(account filter lines; parent column `ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES.Name`). The export may be empty.
Name check (right after this export): `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>`
prints the file summaries but no `row:` line.

## Build rows
`<RUN>/rows.json` (header only):
```json
{"ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES.csv": [{"Name": "<CODE>", "Description": "<DESC>", "StructureInstanceCode": "<COA>", "KeyFlexfieldCode": "GL#", "ApplicationShortName": "GL"}]}
```
`ApplicationShortName` must be `GL`. With `SQLGL` Oracle refuses the row with JBO-27014 "Attribute ChartOfAccountsId ... is
required" (VERIFIED): the chart is found from StructureInstanceCode + KeyFlexfieldCode + ApplicationShortName.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

### Account filter lines (GUESS, not tested)
To say which accounts the rule carries forward, add rows to `ORA_GL_ENCUMBRANCE_CARRY_FWD_ACC_RULES.csv` with the parent
column set to `<CODE>` and, per segment, `Segment<n>Low` / `Segment<n>High` (values of that segment) or `Segment<n>TreeCode`.
Read real segment values live before you use them. Load such lines only after a header-only test passed.

## Import
Before importing, check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>`
shows one `row:` (user-name values are shown as `<hidden>`).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage General Ledger Encumbrance Carry Forward Rules" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 2 loaded (Oracle counts both business
objects), 0 failed. Keep `fsm_process_id`. On a refusal, read `log_messages` in `<RUN>/import/import_result.json`; a refused
row creates nothing. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows your header with
   `ApplicationShortName` `GL`. No REST resource for these rules was found; the export is the proof.

## Rules and limits
- New rules only. Never put an existing rule's row in the ZIP (merge by key = update).
- A rule does nothing until someone runs the year-end carry forward with it.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_CF1` on an existing chart of accounts: try 1 with `SQLGL` -> ProcessId 4489896, refused (JBO-27014
ChartOfAccountsId required), nothing created (export: 0 rows). Try 2 with `GL` -> ProcessId 4489905, Succeeded 2/2;
compare PASS (`added_prefix_rows=1`, 0 changed).
