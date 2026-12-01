# Manage Intercompany Period Status (FUN_MANAGE_INTERCOMPANY_PERIOD_STATUS) - FSM CSV

## What it is and when to use
Intercompany period status opens or closes intercompany accounting periods per intercompany transaction type. Periods
come from the intercompany calendar set in Manage Intercompany System Options. Use this skill to load a period status
row for a transaction type through the FSM setup task CSV import.
Status: FAILED TO VERIFY. The import accepts the row (VERIFIED: "1 rows were processed, 0 failed"), but the row could not be
read back: the task export does not list it and no REST resource exists. Treat every step after the import as GUESS.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Intercompany Period Status" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<TRX_TYPE>` | intercompany transaction type code (must exist; for a test, your own disabled type from the intercompany-transaction-types skill) | |
| `<CALENDAR>` | the intercompany calendar (should be the one in Manage Intercompany System Options, column UserPeriodSetName) | |
| `<PERIOD_TYPE>`, `<PERIOD>`, `<YEAR>`, `<NUM>`, `<START>`, `<END>`, `<YEAR_START>`, `<QTR_START>` | the period, read live (Prerequisite 2) | `Dec-26`, `2026`, `12` |
| `<STATUS>` | `O` open (sent in our test; GUESS for the code list: O open, C closed) | `O` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder; its name holds the environment name: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The intercompany calendar: export task FUN_MANAGE_INTERCOMPANY_SYSTEM_OPTIONS (read-only) and read
   `UserPeriodSetName` in `FUN_INTERCO_SYSTEM_OPTION.csv`. If it is empty (as on the test environment), intercompany
   periods are not set up; setting it changes the environment's single system-options row (shared): do not do that on a
   shared environment.
2. The period: `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/accountingPeriodsLOV --query "limit=500" --token-cache auto --no-open-browser`
   and pick the row with `PeriodSetNameId` = `<CALENDAR>` and `AdjustmentPeriodFlag` false (fields PeriodNameId, PeriodType,
   StartDate, EndDate, PeriodYear, PeriodNumber). VERIFIED read. (Filters with `q=` on this LOV returned 0: filter on your side.)
3. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_PERIOD_STATUS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `FUN_INTERCO_PERIOD_STATUS.csv` (TrxTypeCode, PeriodName, IntecoCalendar, IntecoPeriodType, PeriodYear,
StartDate, EndDate, YearStartDate, QuarterStartDate, Status, PeriodNum, Context).

## Build rows
```json
{"FUN_INTERCO_PERIOD_STATUS.csv": [{"TrxTypeCode": "<TRX_TYPE>", "PeriodName": "<PERIOD>", "IntecoCalendar": "<CALENDAR>", "IntecoPeriodType": "<PERIOD_TYPE>", "PeriodYear": "<YEAR>", "PeriodNum": "<NUM>", "StartDate": "<START>", "EndDate": "<END>", "YearStartDate": "<YEAR_START>", "QuarterStartDate": "<QTR_START>", "Status": "<STATUS>"}]}
```
Dates as `YYYY/MM/DD`.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <TRX_TYPE> --stamp-now --out <RUN>/period.zip`

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/period.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Period Status" --run-dir <RUN>/import`
VERIFIED: status `Succeeded`, 1 loaded, 0 failed; the log says "A total of 1 rows were processed. 0 rows of them failed".

## Read back
GUESS: export again and compare (`compare_fsm_exports.py ... --prefix <TRX_TYPE>`). On the test environment the after-export
showed no row (`added_prefix_rows=0`), most likely because no intercompany calendar is set in the system options. No REST
resource for intercompany periods exists (404). Check on the Manage Intercompany Period Status page instead.

## Rules and limits
- Period status is per transaction type: use your own type so no one else's intercompany transactions open or close.
- Do not set the intercompany calendar in the system options on a shared environment (single shared row).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Own disabled type `FSCRT_SS_GF_ITR`, test calendar, period Dec-26, status O -> ProcessId 4502967, Succeeded 1/1; after-export
compare added 0, changed 0; no REST read-back possible.
