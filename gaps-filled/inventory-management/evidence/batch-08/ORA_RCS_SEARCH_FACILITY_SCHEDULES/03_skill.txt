# Search Facility Schedules (ORA_RCS_SEARCH_FACILITY_SCHEDULES): create a new record by FSM CSV

## What it is and when to use
Facility schedules (work calendars) say on which days and shifts a facility, carrier or organization works; they are built from workday patterns. The Search Facility Schedules task exports and imports the schedule package. This skill creates a NEW time schedule of your own that uses an EXISTING workday pattern; nothing is assigned to it.

Use this skill to create a NEW facility schedule through the setup task's FSM CSV import (task-level export, then
task-level import of a package that holds only your new rows). It never changes an existing record.

Route: FSM CSV (task-level export and import, FSCR `shared/setup-export/task-level-export` and
`shared/setup-import/task-level-import`). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR repository (pack) root; run every command from there |
| `<GF_SCRIPTS>` | `gaps-filled/inventory-management/scripts` inside `<FSCR_ROOT>` |
| `<RUN_DIR>` | a run folder OUTSIDE the repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 30 characters in total |
| `<TODAY>` | today's date (the server may still show the previous day in its logs; today's date loads fine, VERIFIED) |

## Sign-in
Use FSCR's PKCE login (the person types their own Oracle user name and password in the browser; never type or
print them, and never print tokens or server addresses):
```bash
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If a valid sign-in is already cached (you were told so, or a read-only call works), skip this login and use
`--token-cache auto --no-open-browser` on every command. A sign-in lasts about an hour. On HTTP 401/403 or a call
that hangs, a new sign-in is needed: run the login above if you may, otherwise stop and report "SIGN-IN NEEDED".
On Windows set `PYTHONUTF8=1` first.

Privacy: FSCR starts every export and import file name with the environment name, and the process log names the
submitting user. The export and import scripts also print `Wrote <file path>` lines that contain the environment
name. Never paste file names, folder listings, script output or raw log text into a report; quote only codes,
counts and ProcessIds. FSCR scripts print `StatusCode: (unknown)` or `StatusCode: (no result yet)` even on success; those lines are normal. The
import also prints its ProcessId on screen as `Started setup task CSV import process: <ProcessId>`.

## Prerequisites
1. An existing workday pattern of type TIME (only referenced; see Step 2).

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_RCS_SEARCH_FACILITY_SCHEDULES --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ZMM_SR_SCHEDULE.csv` (schedules) with `ZMM_SR_SCHEDULE_TRANSLATION.csv`, `ORA_SCHEDULE_WORKDAY_PATTERNS.csv` (patterns used by each schedule) and `ORA_SCHEDULE_EXCEPTION_ASSOCIATION.csv` (exceptions; send none).
Check that `<NAME>` is not in the export: `inspect_export.py "<zip>" --grep <NAME>` still prints each CSV's header
and total row count, plus a final `matching rows for '<NAME>': N` line; there must be no (indented) `row:` line whose key column equals `<NAME>` exactly
(`--grep` matches part of a value, so an older record whose name merely starts the same way can show up; that one
does not block you). If the exact name exists, pick
another `<NAME>`; never reuse or update an existing record.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "ZMM_SR_SCHEDULE.csv": [
    {
      "ScheduleName": "<NAME>",
      "ScheduleDesc": "<NAME> test schedule",
      "EffectiveFromDate": "<TODAY as YYYY/MM/DD>",
      "EffectiveToDate": "2045/12/31",
      "ScheduleTypeCode": "TIME",
      "DeletedFlag": "N",
      "WeekStartCode": "MONDAY",
      "HcmScheduleMappedFlag": "N"
    }
  ],
  "ZMM_SR_SCHEDULE_TRANSLATION.csv": [
    {
      "ZMM_SR_SCHEDULE.ScheduleName": "<NAME>",
      "Language": "US",
      "ScheduleDesc": "<NAME> test schedule",
      "ScheduleName": "<NAME>",
      "SourceLang": "US"
    }
  ],
  "ORA_SCHEDULE_WORKDAY_PATTERNS.csv": [
    {
      "ZMM_SR_SCHEDULE.ScheduleName": "<NAME>",
      "PatternName": "<existing TIME workday pattern name>",
      "PatternSeqNum": "1",
      "PatternTypeCodeTransient": "TIME"
    }
  ]
}
```
Take an existing workday pattern of type TIME from the Step 1 export (`inspect_export.py "<zip>" --rows 40`: column PatternName of `ORA_SCHEDULE_WORKDAY_PATTERNS.csv` rows with PatternTypeCodeTransient TIME). That CSV lists only patterns already used by a schedule, which is enough: any of them will do, and it is only referenced. Use the rows exactly as shown above; optional columns of other schedules (CategoryCode, QtrlyTypeCode) can stay empty (VERIFIED loaded). The CSVs have CreatedBy and LastUpdatedBy columns: the build command fills them from the export's metadata (`--audit-from-metadata`).

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip" --audit-from-metadata
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_RCS_SEARCH_FACILITY_SCHEDULES --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
  --output-dir "<RUN_DIR>/import" --token-cache auto --no-open-browser
```
Note the ProcessId: the 15-digit number in the written file names, just before `.json` or `_process_log.txt` (for example 100004744433283). It is
the key to the full process log. The "Request ID" inside the log is a different number (the ESS request).
Check the log with the helper; do not print the raw log (it is one line with literal `\r\n` and names the
environment and the submitter):
```bash
python3 <GF_SCRIPTS>/check_import_log.py "<RUN_DIR>/import/<the only *_process_log.txt file in that folder>"
```
It must end with `IMPORT RESULT: OK (0 failed objects)`. Look at the business object line too: an insert error
shows there as `Completed with errors` with a JBO message even when the row count says `0 rows of them failed`.
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4.

## Step 4: Read back
1. Export again into `<RUN_DIR>/export_after` (same command as Step 1, other folder).
2. Compare:
   ```bash
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before "<RUN_DIR>/export_before/<zip>" \
     --after "<RUN_DIR>/export_after/<zip>" --prefix <PREFIX>
   ```
   It must end with `RESULT: PASS`, and `<NAME>` must appear in the bracketed list after `<PREFIX> rows added N` on the
   line of each CSV you sent rows for (N is the number of your rows in that CSV; the list also shows any prefix names
   your rows only refer to, so it can be longer than N); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. Read it back by REST as well (VERIFIED, resource exists):
   ```bash
   python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
     "/fscmRestApi/resources/11.13.18.05/schedules?q=Name='<NAME>'&fields=Name,ScheduleTypeCode&onlyData=true" --token-cache auto --no-open-browser \
     --output "<RUN_DIR>/rest_readback.json"
   ```
   `count` must be 1.

## Rules and limits
- ScheduleName must be unique (a 16-character name VERIFIED; maximum not known, GUESS: 30).
- Never add exceptions or patterns to someone else's schedule.
- The import log counts 1 object for the schedule with its pattern and translation (VERIFIED).
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Schedule FSCRT_HF_GF_SCH1 with one existing 5-workday pattern. Export before: 31 schedules. Import ProcessId 100004743574005: 0 failed objects. Export after: 32, existing changed 0. REST count 1.
