# Manage Statement Cycles (AR_MANAGE_STATEMENT_CYCLES): create a statement cycle by FSM CSV import

## What it is and when to use
A Receivables statement cycle decides how often customer statements are printed (weekly, monthly, quarterly) and on
which day. Use this skill to create a NEW statement cycle through the setup task's FSM CSV import, with no screen work.
It never changes or deletes an existing cycle. (Oracle has no public REST resource for statement cycles: the FSM
export is the read-back.) VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new cycle name, starting with `<PREFIX>` (upper case, underscores), at most 15 characters in total |
| `<INTERVAL>` | `WEEKLY`, `MONTHLY` or `QUARTERLY` |
| `<DAY>` | statement day: 1 to 7 for WEEKLY, 1 to 30 for MONTHLY, 1 to 90 for QUARTERLY (if you have no business value, use MONTHLY and 15) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or
user names; keep every export and log inside `<RUN>`.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again.

## Prerequisites
1. None. A statement cycle is a stand-alone record. VERIFIED
2. The interval values come from the `IntervalName` column of the seeded `AR_STATEMENT_CYCLE_INTERVAL.csv` in the same
   export, with the allowed day range in `LowDay`/`HighDay` (MONTHLY 1-30, QUARTERLY 1-90, WEEKLY 1-7). Use one of
   those values; do not invent one. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_STATEMENT_CYCLES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The package has 3 CSVs: `AR_STATEMENT_CYCLE.csv` (the cycles), `AR_STATEMENT_CYCLE_DATE.csv` (generated statement
dates per business unit) and `AR_STATEMENT_CYCLE_INTERVAL.csv` (seeded intervals). VERIFIED
Check that `<NAME>` is not already in `AR_STATEMENT_CYCLE.csv`. If it is, choose another name; never reuse it.

## Build rows
Write `<RUN>/rows.json` with ONE row for `AR_STATEMENT_CYCLE.csv` only:
```json
{"AR_STATEMENT_CYCLE.csv": [{"Name": "<NAME>", "Description": "<PREFIX> test statement cycle",
  "Interval": "<INTERVAL>", "Day": "<DAY>", "Status": "A"}]}
```
- Leave `AR_STATEMENT_CYCLE_DATE.csv` empty: statement dates are generated later in Oracle. VERIFIED
- Leave audit columns empty; Oracle fills them. VERIFIED
- `Status` `A` = active (seen on every existing row). VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your row):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new_cycle.zip --max-len Name=15
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_STATEMENT_CYCLES --zip-file <RUN>/new_cycle.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log, which the command saves in `<RUN>/import` (`..._process_log.txt`). That log also holds the submitter's
user name, so never print it whole; read it with
`python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>`, which shows only row counts, totals
and error messages. Success reads "StatementCycle ...
A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_STATEMENT_CYCLES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = the compare exits 0, `AR_STATEMENT_CYCLE.csv: ... added 1, removed or changed 0`, the added row shows `<NAME>` with your interval
and day, and the last line reads "only prefix rows added, nothing removed or changed". If 0 rows were added it prints "no rows were added" and "CHECK FAILED": run `log_summary.py` on the process log and read the failed row's message. VERIFIED

## Rules and limits
- Create only; this skill never updates or deletes a cycle. Any row whose Name already exists would update it.
- `Day` must fit the interval's LowDay..HighDay range from AR_STATEMENT_CYCLE_INTERVAL. GUESS (range from the seeded
  rows; an out-of-range day was not tried).
- Name length: at most 15 characters. VERIFIED: a 15-character name loaded; a 16-character name was refused with "Value ... for field Name exceeds the maximum length allowed" (row failed, nothing created). With a 12-character prefix such as `FSCRT_AB_GF_` only 3 characters remain; `--max-len Name=15` stops a long name before the import.
- Only rows in `AR_STATEMENT_CYCLE.csv` are needed. The built package keeps the other two CSVs as header only. In the
  log, StatementCycleInterval shows 0 rows and the Statement Cycle Date object shows "This object was already
  processed" with no row count; both are normal. VERIFIED

## Worked example
Created `FSCRT_AM_GF_SC1` (MONTHLY, day 15): import ProcessId 100004743474598; after-export: AR_STATEMENT_CYCLE.csv
row count +1 (1 added), 0 removed or changed. VERIFIED
