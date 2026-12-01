# Manage Revenue Scheduling Rules (AR_MANAGE_REVENUE_SCHEDULING_RULES): create a revenue scheduling rule by FSM CSV import

## What it is and when to use
A revenue scheduling rule (accounting rule) spreads the revenue of an invoice line over periods, for example 50% in
each of two months. Use this skill to create a NEW fixed-duration rule through the setup task's FSM CSV import, with
no screen work. It never changes an existing or seeded rule. Oracle's REST API has only a read-only list of values
(revenueSchedulingRulesLOV); the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new rule name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<SET>` | the reference data set code, for example `COMMON` (seeded rules use it) |
| `<N>` | number of periods (Occurrences) |
| `<PCT>` | percent per period; the N percents must add up to 100 |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. A scheduling rule is a stand-alone row in a reference data set. VERIFIED
2. Copy the codes from a seeded fixed rule in the export (for example "12 Months Fixed"): Type `A` (fixed schedule),
   DeferredRevenueFlag `N`, Status `A`. Other Type values seen: `PP_DR_ALL`, `PP_DR_PP` (daily rate rules). VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_REVENUE_SCHEDULING_RULES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 2 CSVs: `AR_ACCOUNTING_RULE.csv` (Name, SetCode, Type, Occurrences, DeferredRevenueFlag, Status,
Description, CalendarId, Frequency, ModuleId, flexfield and audit columns) and `AR_ACCOUNTING_RULE_SCHEDULE.csv`
(AR_ACCOUNTING_RULE.Name, AR_ACCOUNTING_RULE.SetCode, PeriodNumber, Percent, RuleDate, SetCode). VERIFIED
Check that `<NAME>` is not already in `AR_ACCOUNTING_RULE.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_ACCOUNTING_RULE.csv": [{"Name": "<NAME>", "SetCode": "<SET>", "Description": "<PREFIX> test fixed rule",
   "Type": "A", "Occurrences": "<N>", "DeferredRevenueFlag": "N", "Status": "A"}],
 "AR_ACCOUNTING_RULE_SCHEDULE.csv": [
  {"AR_ACCOUNTING_RULE.Name": "<NAME>", "AR_ACCOUNTING_RULE.SetCode": "<SET>", "PeriodNumber": "1", "Percent": "<PCT>", "SetCode": "<SET>"},
  {"AR_ACCOUNTING_RULE.Name": "<NAME>", "AR_ACCOUNTING_RULE.SetCode": "<SET>", "PeriodNumber": "2", "Percent": "<PCT>", "SetCode": "<SET>"}]}
```
- One schedule row per period, PeriodNumber 1 to `<N>`; the example shows `<N>` = 2. VERIFIED (2 periods of 50)
- Leave `ModuleId`, `CalendarId` and `Frequency` empty: they are internal values or not used by a fixed rule; never
  copy an internal ID from an export. The rule loaded and read back with them empty. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len Name=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_REVENUE_SCHEDULING_RULES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "DistributionRule ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". The log counts only the rule; the compare shows the schedule rows. VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_REVENUE_SCHEDULING_RULES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `AR_ACCOUNTING_RULE.csv ... added 1` and `AR_ACCOUNTING_RULE_SCHEDULE.csv ... added <N>`, all with `<NAME>`,
nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose name (and set) already exists would update that record: never send one.
- Percents must add up to 100 for a fixed rule. GUESS (the test used 50 + 50; a wrong total was not tried).
- Name length: 15 characters loaded; longer names were not tried (`--max-len Name=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_RS1` (Type A, 2 periods of 50%): import ProcessId 100004744444688; after-export: 1 rule and 2
schedule rows added, 0 removed or changed. VERIFIED
