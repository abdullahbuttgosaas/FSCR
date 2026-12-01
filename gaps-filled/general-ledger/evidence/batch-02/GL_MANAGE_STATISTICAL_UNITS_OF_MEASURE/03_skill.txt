# Manage Statistical Units of Measure (GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE) - FSM CSV

## What it is and when to use
A statistical unit of measure (for example "Head count" or "Square metres") is attached to one value of the natural
account segment. Journals that use that account can then carry statistical amounts in that unit. Use this skill to add a
unit to an account value that has none, through the FSM setup task CSV import.
Status: WRITTEN, NOT LOADED (unsafe to test on a shared environment, see "Rules and limits"). Columns and file name are
VERIFIED from a live read-only export; every load step below is GUESS.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Statistical Units of Measure" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<COA>` | chart of accounts structure instance code; read it live (Prerequisite 1) | |
| `<ACCOUNT>` | an existing value of the chart's natural account segment, that you own and that has no unit yet | `9001` |
| `<UOM>` | unit name, free text (length limit not checked) | `Head count` |
| `<DESC>` | description | `Employees for allocation by head count` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`
(one per folder; written `<RUN>/before/*.zip`). Never share that name. REST answers hold server addresses and user names:
show only the fields you need.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The chart of accounts: from a ledger, `ledgersLOV` gives `ChartOfAccountsId`; `chartOfAccountsLOV` with
   `q=StructureInstanceId=<ChartOfAccountsId>` gives `StructureInstanceCode` = `<COA>` (same commands as the
   encumbrance-carry-forward-rules skill). VERIFIED.
2. The account value exists and is yours. The natural account value set of the chart is usually named
   `<segment> <COA>`; list it read-only:
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode LIKE '%<COA>%'" --query "fields=ValueSetCode,MaximumLength" --token-cache auto --no-open-browser`
   then read the value with `.../valueSets/<value set code, spaces as %20>/child/values?q=Value='<ACCOUNT>'` (`"count": 1`).
   To use a new value of your own, create it first by REST POST on that `child/values` resource (one POST, new value
   only, see the budget-scenarios skill for the pattern) when MaximumLength allows your name. GUESS for this chart use.
3. The account has no unit yet: in the export below, `inspect_export.py <RUN>/before/*.zip --match <ACCOUNT>` prints no
   `row:` line. If it has one, stop: loading would UPDATE that unit (FSM import merges by key).
4. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `GL_STAT_ACCOUNT_UOM.csv`, columns AccountSegmentValue, ApplicationShortName, KeyFlexfieldCode,
StructureInstanceCode, UnitOfMeasure, Description and the who-columns. One row per account value that has a unit.

## Build rows
`<RUN>/rows.json` (GUESS: modelled on the encumbrance carry forward rule header, where `GL` / `GL#` were VERIFIED):
```json
{"GL_STAT_ACCOUNT_UOM.csv": [{"AccountSegmentValue": "<ACCOUNT>", "StructureInstanceCode": "<COA>", "KeyFlexfieldCode": "GL#", "ApplicationShortName": "GL", "UnitOfMeasure": "<UOM>", "Description": "<DESC>"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <ACCOUNT> --stamp-now --out <RUN>/uom.zip`
(`--prefix` must be text every row holds; with a test-owned account value use your test prefix.)

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/uom.zip --project-root <PROJECT_ROOT> --task-name "Manage Statistical Units of Measure" --run-dir <RUN>/import`
Expected (GUESS): status contains `Succeeded`, 1 loaded, 0 failed. Keep `fsm_process_id`. Never import twice.

## Read back
Export again to `<RUN>/after`, then
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <ACCOUNT>`
must end with `-> PASS` (1 row added, 0 changed).

## Rules and limits
- Unsafe on a shared environment: the unit attaches to an EXISTING account value of a shared chart of accounts. From then
  on every statistical journal on that account (other people's too) uses the unit, and the CSV route cannot remove it.
- Safe only when the account value is your own: a test-owned chart of accounts, or a new value you created in the chart's
  natural account value set. On the environment where this skill was written, no account value set accepted a value
  long enough for a test prefix (the test chart's account values have at most 4 characters), so it was not loaded.
- Never send a row for an account that already has a unit (that updates it).

## Worked example
None loaded. Read-only export of the task: `GL_STAT_ACCOUNT_UOM.csv` with 0 rows (no account has a unit yet).
