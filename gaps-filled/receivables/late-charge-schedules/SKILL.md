# Manage Late Charge Schedules (AR_MANAGE_LATE_CHARGE_SCHEDULES): create a late charge schedule by FSM CSV import

## What it is and when to use
A late charge schedule gives the interest rate (or amount) charged on overdue amounts per interest tier (days
late). Use this skill to create a NEW schedule with one dated header and a rate per tier through the setup task's
FSM CSV import, with no screen work. It never changes an existing schedule. A schedule is used only when a customer
profile class names it. The FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new schedule name (ScheduleName), starting with `<PREFIX>`, at most 15 characters |
| `<TIER>` | an existing interest tier (aging method of type INTTIER), see Prerequisites |
| `<DATE>` | header start date, YYYY-MM-DD |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. An interest tier: an aging method with AgingType `INTTIER`. List them read-only with the export of task
   `IEX_MANAGE_AGING_METHODS` (`IEX_AGING_BUCKET.csv`, AgingType column) and note its line numbers
   (`IEX_AGING_BUCKET_LINE.csv`, BucketSequenceNum). If you need a test tier, create one with the interest tiers
   skill first (`interest-tiers/SKILL.md`). VERIFIED (a test tier with lines 1 and 2 was used)
2. No customer profile uses a new schedule until someone selects it there. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_LATE_CHARGE_SCHEDULES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `AR_CHARGE_SCHEDULES.csv` (ScheduleName, ScheduleDescription), `AR_CHARGE_SCHEDULE_HEADER.csv`
(StartDate, EndDate, BucketName = the tier, SetCode, ScheduleHeaderType, Status) and `AR_CHARGE_SCHEDULE_LINE.csv`
(one row per tier line: BucketSequenceNum, Rate or Amount). Children are keyed by the schedule name and the header's
StartDate, EndDate, BucketName and SetCode. VERIFIED

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_CHARGE_SCHEDULES.csv": [{"ScheduleName": "<NAME>", "ScheduleDescription": "<NAME> test schedule"}],
 "AR_CHARGE_SCHEDULE_HEADER.csv": [{"AR_CHARGE_SCHEDULES.ScheduleName": "<NAME>", "StartDate": "<DATE>",
   "BucketName": "<TIER>", "SetCode": "COMMON", "ScheduleHeaderType": "PERCENTAGE", "Status": "A"}],
 "AR_CHARGE_SCHEDULE_LINE.csv": [
  {"AR_CHARGE_SCHEDULES.ScheduleName": "<NAME>", "AR_CHARGE_SCHEDULE_HEADER.StartDate": "<DATE>",
   "AR_CHARGE_SCHEDULE_HEADER.BucketName": "<TIER>", "AR_CHARGE_SCHEDULE_HEADER.SetCode": "COMMON",
   "BucketSequenceNum": "1", "BucketName": "<TIER>", "SetCode": "COMMON", "Rate": "1"},
  {"AR_CHARGE_SCHEDULES.ScheduleName": "<NAME>", "AR_CHARGE_SCHEDULE_HEADER.StartDate": "<DATE>",
   "AR_CHARGE_SCHEDULE_HEADER.BucketName": "<TIER>", "AR_CHARGE_SCHEDULE_HEADER.SetCode": "COMMON",
   "BucketSequenceNum": "2", "BucketName": "<TIER>", "SetCode": "COMMON", "Rate": "2"}]}
```
- One line per line of `<TIER>`, with the same BucketSequenceNum values the tier has. VERIFIED (tier with lines 1, 2)
- `PERCENTAGE` with `Rate` = percent per tier. `AMOUNT` with `Amount` is the other type. GUESS (AMOUNT not tried)
- Leave EndDate empty in the header and in the lines' header key columns. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len ScheduleName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_LATE_CHARGE_SCHEDULES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "ChargeSchedule ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed:
0" (header and lines are counted under the schedule). VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_LATE_CHARGE_SCHEDULES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = schedules `added 1`, header `added 1`, lines `added` one per tier line, all with `<NAME>`. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded. GUESS for longer.
- The schedule is active (Status A) but unused until a profile class names it; do not add it to a profile class.

## Worked example
Created `FSCRT_AM_GF_LC1` on a test interest tier with lines 1 and 2 (1% and 2%): import ProcessId 100004743561924;
after-export: 1 schedule, 1 header, 2 lines added, 0 removed or changed. VERIFIED
