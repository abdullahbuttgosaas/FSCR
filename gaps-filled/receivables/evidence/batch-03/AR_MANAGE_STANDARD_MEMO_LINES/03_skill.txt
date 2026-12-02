# Manage Standard Memo Lines (AR_MANAGE_STANDARD_MEMO_LINES): create a standard memo line by FSM CSV import

## What it is and when to use
A standard memo line is a reusable invoice line (goods, services, freight, charges...) that users pick on manual
transactions and that AutoAccounting can use. Use this skill to create a NEW memo line through the setup task's FSM
CSV import, with no screen work. It never changes an existing memo line. Oracle's REST API has only a read-only list
(`memoLinesLOV`), which this skill uses for the read-back besides the export. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new memo line name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<SET>` | the reference data set code, for example `COMMON` |
| `<TYPE>` | line type copied from an existing row: `LINE` (seen also: CB, REV, FREIGHT) |
| `<START>` | effective start date, `YYYY-MM-DD` |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create for a plain `LINE` memo line. VERIFIED
2. Optional data the line can point to (tax code, unit of measure, revenue scheduling rule, reference accounts per
   business unit in `AR_REF_ACCT_MEMO_LINE.csv`) was not used in the test; leave those columns empty unless you know
   the target values. GUESS for those columns.

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_STANDARD_MEMO_LINES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `AR_MEMO_LINE.csv` (SetCode, Name, LineType, Description, EffectiveStartDate,
EffectiveEndDate, TaxCode, UomCode, UnitStdPrice, AccountingRuleName ...), `AR_REF_ACCT_MEMO_LINE.csv` (accounts per
business unit; empty in the test environment) and `AR_MEMO_LINE_TRANSLATION.csv`. VERIFIED Check that `<NAME>` is not
already in `AR_MEMO_LINE.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_MEMO_LINE.csv": [{"SetCode": "<SET>", "Name": "<NAME>", "LineType": "<TYPE>",
   "Description": "<PREFIX> test memo line", "EffectiveStartDate": "<START>"}],
 "AR_MEMO_LINE_TRANSLATION.csv": [{"AR_MEMO_LINE.SetCode": "<SET>", "AR_MEMO_LINE.Name": "<NAME>", "Name": "<NAME>",
   "Description": "<PREFIX> test memo line", "Language": "US", "SourceLang": "US"}]}
```
- Send the base-language translation row (Language = SourceLang = `US`) with the same Name and Description. VERIFIED
- An empty EffectiveEndDate leaves the line open-ended. VERIFIED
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
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_STANDARD_MEMO_LINES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "MemoLine ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed: 0".
VERIFIED
Optional REST check: `python <SKILL_DIR>/scripts/rest_read.py --fscr-root <FSCR_ROOT> /fscmRestApi/resources/11.13.18.05/memoLinesLOV --limit 500`
lists every memo line; your `<NAME>` must be in it (a `q=` filter on Name returned HTTP 400, so filter the output
yourself, for example with grep or findstr). VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_STANDARD_MEMO_LINES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `AR_MEMO_LINE.csv ... added 1` and `AR_MEMO_LINE_TRANSLATION.csv ... added 1`, both with `<NAME>`, nothing
removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose name (and set) already exists would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len Name=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_ML1` (COMMON, LINE): import ProcessId 100004744496118; after-export: 1 memo line and 1
translation added, 0 removed or changed; memoLinesLOV lists it. VERIFIED
