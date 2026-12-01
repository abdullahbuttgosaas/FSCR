# Manage Processing Schedules (GL_MANAGE_PROCESSING_SCHEDULES) - FSM CSV

## What it is and when to use
A General Ledger processing schedule is a named run pattern tied to an accounting calendar (for example "first day of
each period"), used when you schedule GL processes such as AutoPost or allocations by period. Use this skill to create a
NEW schedule through the FSM setup task CSV import. It never updates an existing schedule or calendar. VERIFIED (loaded
and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Processing Schedules" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new schedule name (15 characters loaded fine; limit not checked) | `MYCO_PERIOD_DAY1` |
| `<CALENDAR>` | an existing accounting calendar name; read it live (Prerequisite 1) | |
| `<DAY>` | run day within the period, as a number (`1` = first day: VERIFIED loaded; other numbers GUESS) | `1` |
| `<TIME>` | run time, written `1970/01/01 HH:MM:SS.0` (only the time part counts; format copied from Oracle's export, VERIFIED) | `1970/01/01 00:00:00.0` |
| `<ENABLED>` | `Y` or `N`. Use `N` while testing | `N` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`;
below it is written `<RUN>/before/*.zip`. The file name names the environment: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`; the REST read below does not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(own login). About one hour; on 401/403 sign in again.

## Prerequisites
1. The accounting calendar exists. Read it live:
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/accountingCalendarsLOV --query "q=PeriodSetName='<CALENDAR>'" --token-cache auto --no-open-browser`
   must return `"count": 1`. Use its `PeriodSetName` for both calendar columns. The schedule only points to the calendar;
   the calendar is not changed. VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_PROCESSING_SCHEDULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Name check (right after this export): `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints the file summary but no `row:` line.
File: `GL_SCHEDULE.csv` (one row per schedule). When you show rows, leave out CreatedBy/LastUpdatedBy (user names).

## Build rows
`<RUN>/rows.json`:
```json
{"GL_SCHEDULE.csv": [{"ScheduleName": "<CODE>", "PeriodSetName": "<CALENDAR>", "UserPeriodSetName": "<CALENDAR>", "RunDay": "<DAY>", "RunTime": "<TIME>", "EnabledFlag": "<ENABLED>"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Before importing, check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Processing Schedules" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 1 loaded, 0 failed. Keep `fsm_process_id`.
Never import the same ZIP twice; after a dropped connection wait 2 minutes and read back.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_PROCESSING_SCHEDULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS` (N to N+1 rows).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows your values.
No REST resource for processing schedules was found; the export is the proof.

## Rules and limits
- New schedules only. Never put an existing schedule's row in the ZIP (merge by key = update).
- No delete through this route; a test schedule stays. Keep it disabled.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_PS1` (an existing calendar, day 1, 00:00, disabled) -> FSM ProcessId 4489826, Succeeded 1/1;
compare PASS (`added_prefix_rows=1`, 0 changed).
