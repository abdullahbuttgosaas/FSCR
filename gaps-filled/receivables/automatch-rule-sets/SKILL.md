# Manage AutoMatch Rule Sets (AR_MANAGE_AUTOMATCH_RULE_SETS): create an AutoMatch rule set by FSM CSV import

## What it is and when to use
An AutoMatch rule set holds the weights and thresholds Receivables uses to recommend which customer and transaction
a receipt belongs to (lockbox and receipt application). Use this skill to create a NEW rule set through the setup
task's FSM CSV import, with no screen work. It never changes an existing rule set. Oracle has no public REST resource
for AutoMatch rule sets: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new rule set name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<SET>` | the reference data set code, for example `COMMON` |
| `<START>` | start date, `YYYY-MM-DD` |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. A rule set is stand-alone in a reference data set. VERIFIED
2. Copy the weights and thresholds from a seeded set in the export ("Default Automatch Rule Set"). VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_AUTOMATCH_RULE_SETS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 2 CSVs: `AR_AUTOMATCH_RULES.csv` (Name, ActiveFlag, weights, thresholds, NumberOfDaysClosed,
RemittanceRegexp, TransactionRegexp, StartDate, EndDate, SetCode ...) and `AR_AUTOMATCH_RULE_DTLS.csv` (optional
string-handling rows; empty in the test environment). VERIFIED Check that `<NAME>` is not already in
`AR_AUTOMATCH_RULES.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_AUTOMATCH_RULES.csv": [{"Name": "<NAME>", "ActiveFlag": "N", "AmountWeight": "0", "CustomerThreshold": "90",
   "CustomerWeight": "50", "Description": "<PREFIX> test AutoMatch rule set", "MinMatchThreshold": "90",
   "NumberOfDaysClosed": "10", "RemittanceRegexp": "^(.*)$", "StartDate": "<START>", "TransactionRegexp": "^(.*)$",
   "TransactionThreshold": "90", "TransactionWeight": "50", "SetCode": "<SET>"}]}
```
- `ActiveFlag` `N` creates the rule set inactive, so no lockbox or receipt process picks it up while you test; set
  `Y` only for a real rule set. VERIFIED (N)
- Weights in the example are copied from the seeded default set (CustomerWeight 50 + TransactionWeight 50 + AmountWeight
  0). VERIFIED
- Send no `AR_AUTOMATCH_RULE_DTLS.csv` rows unless you need string handling (not tested).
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
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_AUTOMATCH_RULE_SETS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "AutomatchRule ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed:
0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_AUTOMATCH_RULE_SETS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `AR_AUTOMATCH_RULES.csv ... added 1` with `<NAME>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose name (and set) already exists would update that record: never send one.
- Weights probably must add up to 100. GUESS (both seeded sets do; another total was not tried).
- Name length: 15 characters loaded; longer names were not tried (`--max-len Name=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_MR1` (inactive, weights 50/50/0, thresholds 90): import ProcessId 100004743492072; after-export:
1 rule set added, 0 removed or changed. VERIFIED
