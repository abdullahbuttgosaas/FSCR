# Manage Budget Calendars (ORA_XCC_MANAGE_BUDGETS_CALENDARS) - FSM CSV, new calendar

## What it is and when to use
The FSM task "Manage Budget Calendars" (task code `ORA_XCC_MANAGE_BUDGETS_CALENDARS`, Budgetary Control) exports and
imports the same calendar objects as the General Ledger accounting calendar task: one `GL_PERIOD_SET.csv` row per
calendar and its periods in `GL_PERIOD_DEF.csv` (VERIFIED: same files and the same calendars and periods as
`GL_MANAGE_ACCOUNTING_PERIODS`; all calendars show `CalendarTypeCode` = `ACCOUNTING`). Use this skill to create a NEW
calendar with one year of monthly periods through this task's CSV import. VERIFIED (loaded and read back live).

**Safety:** the import only creates calendar rows. A new calendar not assigned to any ledger or budget control setup
affects nobody. Never re-send an existing calendar (it may be used by ledgers and budgetary control) and never open or
change period statuses. Twin skill (same rows, other task): `../accounting-calendar-open-first-period/SKILL.md`.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Budget Calendars" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CAL>` | new calendar name, used as both `PeriodSetName` and `UserPeriodSetName`; **max 15 characters** | `MYCO_CAL1` |
| `<SRC_CAL>` | an existing monthly calendar in the before export to copy (best: `AdjPeriodsNum` 0, `NonAdjPeriodsNum` 12) | |
| `<YEAR>` | a year the source calendar holds, e.g. `2027` | `2027` |
| `<PERIOD_TYPE>` | period type Oracle creates for `<CAL>` (read it back, never invent it) | `MONTH<number>` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`);
the ZIP name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The calendar name is free: `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/accountingCalendarsLOV --query "q=UserPeriodSetName='<CAL>'" --query onlyData=true --token-cache auto --no-open-browser`
   returns `"count": 0`. VERIFIED. (Output holds no user names, but filter `links` if you print more than the count.)
2. `<CAL>` is at most 15 characters, and you send the same value in `PeriodSetName` and `UserPeriodSetName`. VERIFIED:
   no `PeriodSetName` in the export is longer than 15, a 15-character name loaded, and the build with `--max-len 15`
   refuses a longer one. With the 12-character test prefix only 3 characters are left (e.g. `FSCRT_XX_GF_CA1`).
   Check before the export: `python3 -c "assert len('<CAL>')<=15"`.
3. A source calendar `<SRC_CAL>` with 12 monthly non-adjusting periods for `<YEAR>` in the before export (round trip).
4. Import route: an FSCR project with an active Run Book that holds the task.
5. No period type is needed: Oracle creates a new period type for the new calendar itself (VERIFIED: `MONTH<number>`,
   shown by `accountingCalendarsLOV` `PeriodType`). The export has no period type column.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_XCC_MANAGE_BUDGETS_CALENDARS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `GL_PERIOD_SET.csv` (one row per calendar) and `GL_PERIOD_DEF.csv` (one row per period; key
`PeriodSetName` + `PeriodName`; `GL_PERIOD_SET.UserPeriodSetName` links it to the calendar). Show rows only with
`inspect_export.py` (it hides CreatedBy/LastUpdatedBy/LastUpdateLogin).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CAL>` prints no `row:` line.
A calendar with the same name would be updated by the import (merge by key): pick another name.

## Build rows (JSON)
Copy the source calendar row and its `<YEAR>` non-adjusting periods, empty the who-columns, rename the calendar.
Period names (`Jan-27` ...) only need to be unique inside one calendar, so they can stay as copied (VERIFIED). Save as
`<RUN>/mkrows.py` and run `python3 <RUN>/mkrows.py <RUN> <CAL>`:
```python
import zipfile, glob, csv, io, json, sys
run, cal = sys.argv[1], sys.argv[2]
SRC, YEAR = "<SRC_CAL>", "<YEAR>"
z = zipfile.ZipFile(glob.glob(run + "/before/*.zip")[0])
rd = lambda n: list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
s = dict(next(r for r in rd("GL_PERIOD_SET.csv") if r["PeriodSetName"] == SRC))
for k in WHO: s[k] = ""
s.update(UserPeriodSetName=cal, PeriodSetName=cal, Description="Test calendar, no ledger",
         CalendarStartDate=YEAR + "/01/01", LatestYearStartDate=YEAR + "/01/01", ReferencedByLedger="N",
         TotalPeriodsNum="12", SamplePeriodName="Jan-" + YEAR[2:])
defs = []
for r in rd("GL_PERIOD_DEF.csv"):
    if r["PeriodSetName"] == SRC and r["PeriodYear"] == YEAR and r["AdjustmentPeriodFlag"] == "N":
        r = dict(r)
        for k in WHO: r[k] = ""
        r.update({"GL_PERIOD_SET.UserPeriodSetName": cal, "PeriodSetName": cal})
        defs.append(r)
assert len(defs) == 12
json.dump({"GL_PERIOD_SET.csv": [s], "GL_PERIOD_DEF.csv": defs}, open(run + "/rows.json", "w"), indent=1)
```
The dates above assume a calendar year starting 1 January (adjust `CalendarStartDate`/`LatestYearStartDate` to the
first `StartDate` of the copied year otherwise). Copied set values that worked (VERIFIED): `CalendarTypeCode` =
`ACCOUNTING`, `NonAdjPeriodFreqCode` = `MONTH`, `AdjPeriodsNum` = `0`, `NonAdjPeriodsNum` = `12`,
`AdjPeriodFreqCode` = `1_YEAR_END`, `PeriodNameFormatCode` = `MMMYYFY`, `PeriodNameSeparatorCode` = `SEP_DASH`,
`LegacyCalendarFlag` = `N`, `SecurityFlag` = `N`. Copied period values: `PeriodNum` 1-12, `QuarterNum`,
`QuarterStartDate`, `YearStartDate`, `RequiredPrevPrdNum` (0-11), `AdjustmentPeriodFlag` = `N`.

`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CAL> --stamp-now --max-len 15 --out <RUN>/cal.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/cal.zip --match <CAL>` shows 13 `row:` lines (1 + 12).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/cal.zip --project-root <PROJECT_ROOT> --task-name "Manage Budget Calendars" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0
(the calendar with its periods counts as one "Calendar" object). Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_XCC_MANAGE_BUDGETS_CALENDARS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CAL>`
   The last line must be `SUMMARY added_prefix_rows=13 removed_or_changed_existing_rows=0 -> PASS` (13 = 1 calendar +
   12 periods; more if other calendars with the same prefix were added since the before export).
3. REST (VERIFIED): `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/accountingCalendarsLOV --query "q=PeriodSetName='<CAL>'" --query onlyData=true --token-cache auto --no-open-browser`
   -> count 1; note its `PeriodType` (`<PERIOD_TYPE>`, a new `MONTH<number>` owned by this calendar).
4. Periods: `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/accountingPeriodsLOV --query "q=PeriodSetNameId='<CAL>';PeriodType='<PERIOD_TYPE>'" --query onlyData=true --query limit=50 --query fields=EnteredPeriodName,PeriodYear,PeriodNumber,StartDate,EndDate --token-cache auto --no-open-browser`
   -> count 12. (`accountingPeriodsLOV` filters on `PeriodSetNameId`, not `PeriodSetName`.)

## Rules and limits
- New calendars only. Never put an existing calendar or period row in the ZIP (merge by key = update of a calendar
  ledgers use).
- Never open, close or change a period status of any ledger.
- Do not assign the test calendar to a ledger. Calendar name max 15 characters (`--max-len 15`).
- No delete through this route; a test calendar not used by a ledger can stay.
- Keep `<RUN>` private; never print tokens, server addresses or user names (REST `links` hold the server address).

## Worked example
Copied a 12-month calendar without adjusting period, year 2027; new calendar `FSCRT_SS_GF_CA2` -> FSM ProcessId
4503452, Succeeded 1/1; compare PASS with no existing row changed (`added_prefix_rows=26`: the before export predated
another test calendar `FSCRT_SS_GF_CA1` of the same prefix, 13 rows each); REST: calendar count 1 with its own new
`MONTH<number>` period type, 12 periods `Jan-27`..`Dec-27`.
