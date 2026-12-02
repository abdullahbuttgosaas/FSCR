# Manage Transportation Schedules (WSH_MANAGE_TRANSPORTATION_SCHEDULES): create a new record by FSM CSV

## What it is and when to use
Transportation schedules tell Shipping and Receiving on which days and hours a carrier, supplier, customer or organization can ship or receive. A schedule (from the facility schedules) is assigned to a party with a usage (CARRIER, SHIPPING, RECEIVING). This skill assigns an existing schedule to YOUR OWN test carrier; it never changes an existing assignment.

Use this skill to create a NEW transportation schedule assignment for a carrier through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 80 characters in total |
| `<TODAY>` | today's date |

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
counts and ProcessIds. FSCR scripts print `StatusCode: (unknown)` even on success; that line is normal.

## Prerequisites
1. A test carrier of your own with <PREFIX> in its name and no schedule assignment yet. Check first that it does not exist: `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py "/fscmRestApi/resources/11.13.18.05/carriers?q=CarrierName='<carrier name>'" --token-cache auto --no-open-browser --output "<RUN_DIR>/carrier.json"` (count 0 means create it). To create it, run Steps 1 to 4 of this skill for task code `WSH_MANAGE_CARRIERS` instead of WSH_MANAGE_TRANSPORTATION_SCHEDULES (its own run folder, for example `<RUN_DIR>/carrier`), with this rows.json: `{"WSH_CARRIER.csv":[{"PartyNumber":"<carrier name>","CarrierName":"<carrier name>","CarrName":"<carrier name>","EnabledFlag":"Y"}]}` (VERIFIED: Oracle replaces PartyNumber with its own number, so read the real one by REST as shown in Step 2).
2. An existing schedule (only referenced).
3. For this task the Step 1 name check is different: the assignment code carries no prefix, so check the before-export with `--grep <your carrier's party number>` (read in Step 2) instead of `--grep <NAME>`. No `row:` line for that party number means the carrier has no assignment yet.

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code WSH_MANAGE_TRANSPORTATION_SCHEDULES --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `WSH_CALENDAR_ASSIGNMENT.csv` (one row per party assignment) and `ORA_WSH_TRANSPORTATION_SCHEDULE_SITE_ASSIGNMENT.csv` (site-level assignments; it may hold rows in the export, but send none of them: your package carries only your one WSH_CALENDAR_ASSIGNMENT row).
Check that `<NAME>` is not in the export: `inspect_export.py "<zip>" --grep <NAME>` still prints each CSV's header
and total row count, but there must be no line starting with `row:` whose key column equals `<NAME>` exactly
(`--grep` matches part of a value, so an older record whose name merely starts the same way can show up; that one
does not block you). If the exact name exists, pick
another `<NAME>`; never reuse or update an existing record.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "WSH_CALENDAR_ASSIGNMENT.csv": [
    {
      "ScheduleAssignmentCode": "CARRIER-<carrier party number>-CARRIER",
      "AssociationType": "CARRIER",
      "EnabledFlag": "Y",
      "ScheduleUsage": "CARRIER",
      "PartyNumber1": "<carrier party number>",
      "ScheduleName": "<existing schedule name>",
      "PartyName": "<your test carrier name, containing <PREFIX>>"
    }
  ]
}
```
ScheduleAssignmentCode follows Oracle's pattern `<ASSOCIATIONTYPE>-<party number>-<USAGE>` (VERIFIED: the pattern of existing rows, and the new row loaded). Leave ScheduleId1 and ObjectVersionNumber1 empty (VERIFIED: loaded without them).
Read the carrier's party number live (carriers REST does not show it; the trading-community REST does):
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/crmRestApi/resources/11.13.18.05/hubOrganizations?q=OrganizationName='<your carrier name>'&fields=PartyNumber,OrganizationName&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/party.json"
```
Read an existing schedule name live (a schedule is only referenced); write a space in the name as `%20` in the URL:
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/schedules?q=Name='Default%20Schedule'&fields=Name,ScheduleTypeCode&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/schedule.json"
```
(VERIFIED: `Default Schedule` exists here; use any schedule name you were told to use.)

**Name check and read-back for this task:** the assignment code `CARRIER-<party number>-CARRIER` carries no prefix; your prefix travels in PartyName. So in Step 1 check with `--grep <party number>` that your carrier has no assignment row yet, and in Step 4 the compare lists your carrier name (PartyName) as the added value.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code WSH_MANAGE_TRANSPORTATION_SCHEDULES --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
  --output-dir "<RUN_DIR>/import" --token-cache auto --no-open-browser
```
Note the ProcessId: the long number at the end of the written file names (for example 100004744433283). It is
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
   It must end with `RESULT: PASS` and list `<NAME>` among the added codes; existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- One assignment per carrier and usage: use a carrier that has no CARRIER assignment yet (check your export).
- Never assign schedules to other people's carriers, suppliers or customers.
- No REST resource for schedule assignments was checked; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Prerequisite carrier FSCRT_HF_GF_CAR1 created by FSM CSV (ProcessId 100004744475285; Oracle gave it its own party number). Assignment CARRIER-<party>-CARRIER with schedule Default Schedule: import ProcessId 100004743519680, 0 failed objects. Export after: 5 assignments (4 before), existing changed 0.
