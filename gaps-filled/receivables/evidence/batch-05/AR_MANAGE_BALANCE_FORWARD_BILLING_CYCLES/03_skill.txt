# Manage Balance Forward Billing Cycles (AR_MANAGE_BALANCE_FORWARD_BILLING_CYCLES): create a balance forward billing cycle by FSM CSV import

## What it is and when to use
A balance forward billing cycle sets how often balance forward bills are made for customers (for example monthly,
on the last day). Use this skill to create a NEW recurring cycle through the setup task's FSM CSV import, with no
screen work. It never changes an existing cycle. A new cycle is used only when a customer profile names it.
The FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new cycle name (CycleName), starting with `<PREFIX>`, at most 15 characters |
| `<DATE>` | start date, YYYY-MM-DD (today is fine) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. A cycle is stand-alone. VERIFIED
2. No customer profile uses a new cycle until someone selects it there, so creating one changes no billing. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_BALANCE_FORWARD_BILLING_CYCLES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `AR_BALANCE_FORWARD_BILL_CYCLE.csv` (CycleName, Description, BillCycleType, CycleFrequency,
StartDate, LastDay, Day1-Day31, DayMonday-DaySunday, SkipWeekends, SkipHolidays, RepeatDaily, RepeatWeekly,
RepeatMonthly, DayType), `AR_BALANCE_FORWARD_BILL_CYCLE_TRANSLATION.csv` and `AR_BALANCE_FORWARD_BILL_CYCLE_DATE.csv`
(dates of event cycles). VERIFIED Check that `<NAME>` is not already in the cycle CSV.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_BALANCE_FORWARD_BILL_CYCLE.csv": [{"CycleName": "<NAME>", "Description": "<NAME> test cycle",
   "BillCycleType": "RECURRING", "CycleFrequency": "MONTHLY", "StartDate": "<DATE>", "LastDay": "Y",
   "RepeatMonthly": "1"}],
 "AR_BALANCE_FORWARD_BILL_CYCLE_TRANSLATION.csv": [{"AR_BALANCE_FORWARD_BILL_CYCLE.CycleName": "<NAME>",
   "CycleName": "<NAME>", "Description": "<NAME> test cycle", "Language": "US", "SourceLang": "US"}]}
```
- `RECURRING` + `MONTHLY` + `RepeatMonthly` 1 + `LastDay` Y = a cycle on the last day of every month. VERIFIED
- Other frequencies (DAILY, WEEKLY with DayMonday..DaySunday, specific days with Day1..Day31) use the same columns.
  GUESS (only MONTHLY was tried)
- The translation row repeats `<NAME>` in `AR_BALANCE_FORWARD_BILL_CYCLE.CycleName` and `CycleName`. VERIFIED
- The date file is for event cycles; send none for a recurring cycle. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len CycleName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_BALANCE_FORWARD_BILLING_CYCLES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "ConsolidatedBillCycle ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_BALANCE_FORWARD_BILLING_CYCLES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = the cycle CSV and the translation CSV each `added 1` with `<NAME>`; the date CSV added 0. The export shows
StartDate as YYYY/MM/DD. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded (`--max-len CycleName=15`); longer names were not tried. GUESS for longer.
- There is no public REST resource for these cycles: the FSM export is the only read-back. VERIFIED

## Worked example
Created `FSCRT_AM_GF_BF1` (recurring, monthly, last day): import ProcessId 100004743562223; after-export: 1 cycle
and 1 translation added, 0 removed or changed. VERIFIED
