# Manage Credit Scoring Models (ORA_AR_MANAGE_CREDIT_SCORING_MODELS): create a credit scoring model by FSM CSV import

## What it is and when to use
A credit scoring model scores a customer in a credit review from weighted data points and score ranges. Use this
skill to create a NEW, disabled model with one data point and one range through the setup task's FSM CSV import,
with no screen work. It never changes an existing model. The FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new model name, starting with `<PREFIX>`, at most 15 characters |
| `<DP>, <CAT>, <SRC>` | a scorable numeric data point: its DataPointName, DataPointCategory and DataPointSourceCode |
| `<DATE>` | start date, YYYY-MM-DD |
| `<CURRENCY>` | the model currency code, for example USD |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. Pick a data point from `ORA_DATA_POINT.csv` in the before-export where ScorableFlag is Y, DataType is N (number)
   and EnabledFlag is Y. Its three columns DataPointName, DataPointCategory and DataPointSourceCode are `<DP>`,
   `<CAT>` and `<SRC>`. VERIFIED
2. The new model is created disabled (`EnabledFlag` N), so no credit review uses it. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_AR_MANAGE_CREDIT_SCORING_MODELS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 5 CSVs: `ORA_AR_CM_SCORING_MODEL.csv` (Name, Currency, EnabledFlag, NullZeroFlag, StartDate, ...),
`ORA_RECEIVABLES_CREDIT_SCORING_MODEL_DETAIL.csv` (data points and weights), `ORA_RECEIVABLES_CREDIT_SCORING_MODEL_
RANGE.csv` (score per value range) and `ORA_DATA_POINT.csv` + `_TRANSLATION` (the data point list, sent header only).
VERIFIED The model files may be empty in your export; that is normal.

## Build rows
Write `<RUN>/rows.json`:
```json
{"ORA_AR_CM_SCORING_MODEL.csv": [{"Name": "<NAME>", "Currency": "<CURRENCY>", "Description": "<NAME> test model",
   "EnabledFlag": "N", "NullZeroFlag": "N", "StartDate": "<DATE>"}],
 "ORA_RECEIVABLES_CREDIT_SCORING_MODEL_DETAIL.csv": [{"ORA_AR_CM_SCORING_MODEL.Name": "<NAME>",
   "DataPointName": "<DP>", "Category": "<CAT>", "DataPointSourceCode": "<SRC>", "Weight": "100"}],
 "ORA_RECEIVABLES_CREDIT_SCORING_MODEL_RANGE.csv": [{"ORA_AR_CM_SCORING_MODEL.Name": "<NAME>",
   "ORA_RECEIVABLES_CREDIT_SCORING_MODEL_DETAIL.DataPointName": "<DP>",
   "ORA_RECEIVABLES_CREDIT_SCORING_MODEL_DETAIL.Category": "<CAT>",
   "ORA_RECEIVABLES_CREDIT_SCORING_MODEL_DETAIL.DataPointSourceCode": "<SRC>", "RangeSequenceNum": "1",
   "NumCharFlag": "N", "NumRangeFrom": "0", "NumRangeTo": "1000", "RangeFrom": "0", "RangeTo": "1000",
   "Scores": "50"}]}
```
- In the detail CSV the category column is `Category` (in ORA_DATA_POINT.csv it is `DataPointCategory`). VERIFIED
- One data point with weight 100 and one numeric range (NumCharFlag N, from/to in both Num and plain columns)
  loaded. VERIFIED More data points: their weights must add up to 100. GUESS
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
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_AR_MANAGE_CREDIT_SCORING_MODELS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "ScoreModel1 ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed:
0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_AR_MANAGE_CREDIT_SCORING_MODELS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = model, detail and range CSVs each `added 1` with `<NAME>`; `ORA_DATA_POINT.csv` added 0. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded. GUESS for longer.
- Keep EnabledFlag N.

## Worked example
Created `FSCRT_AM_GF_SM1` (disabled, USD, data point "Guaranteed Amount", one range 0-1000 scoring 50): import
ProcessId 100004743563413; after-export: 1 model, 1 detail, 1 range added, 0 removed or changed. VERIFIED
