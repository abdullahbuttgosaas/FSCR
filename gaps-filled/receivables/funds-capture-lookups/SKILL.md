# Manage Funds Capture Lookups (IBY_MANAGE_LOOKUPS:_FUNDS_CAPTURE): add a lookup code to a funds capture lookup type by FSM CSV import

## What it is and when to use
Funds capture lookups are the value lists of Oracle Payments funds capture (for example bank charge bearer or
security credential types). Use this skill to add a NEW lookup code to an existing funds capture lookup type through
the setup task's FSM CSV import, with no screen work. It never changes an existing code or type. The FSM export is the
read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<CODE>` | the new lookup code, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<TYPE>` | the lookup type that gets the code, copied from the export's LookupType column (seen: `IBY_BANK_CHARGE_BEARER`, `IBY_SEC_CRED_TYPES`) |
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
1. The lookup type must exist; pick one from the export (`FUN_APP_GENERIC_LOOKUP.csv`, column LookupType). VERIFIED
2. A new code appears in that type's value list for everyone; add it only to a type where an extra test value does no
   harm, and keep it clearly named with `<PREFIX>`. GUESS (effect on screens not checked)

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_LOOKUPS:_FUNDS_CAPTURE --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 4 CSVs: `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv` and its translation (lookup types; empty in the test
environment), `FUN_APP_GENERIC_LOOKUP.csv` (codes: LookupType, LookupCode, ViewApplicationId, SetCode, Meaning,
Description, EnabledFlag, StartDateActive, ChangeSinceLastRefresh ...) and `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv`.
VERIFIED Check that `<CODE>` is not already in `FUN_APP_GENERIC_LOOKUP.csv` for `<TYPE>`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"FUN_APP_GENERIC_LOOKUP.csv": [{"LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0",
   "SetCode": "<SET>", "Description": "<PREFIX> test lookup code", "EnabledFlag": "Y",
   "Meaning": "<PREFIX> test lookup code", "StartDateActive": "<START>", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv": [{"FUN_APP_GENERIC_LOOKUP.LookupType": "<TYPE>",
   "FUN_APP_GENERIC_LOOKUP.LookupCode": "<CODE>", "FUN_APP_GENERIC_LOOKUP.ViewApplicationId": "0",
   "FUN_APP_GENERIC_LOOKUP.SetCode": "<SET>", "Description": "<PREFIX> test lookup code", "Language": "US",
   "LookupCode": "<CODE>", "LookupType": "<TYPE>", "Meaning": "<PREFIX> test lookup code", "SourceLang": "US",
   "ViewApplicationId": "0", "ChangeSinceLastRefresh": "N"}]}
```
- `ChangeSinceLastRefresh` `N` is REQUIRED in BOTH files. VERIFIED: without it the row was refused with "JBO-27014:
  Attribute ChangeSinceLastRefresh in LookupGenericEO... is required" (and the same for LookupGenericTranslationEO);
  nothing was created.
- `ViewApplicationId` `0` and the translation row are needed, as on every existing code. VERIFIED
- Leave `ModuleId` empty (an internal value); the code loaded without it. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len LookupCode=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IBY_MANAGE_LOOKUPS:_FUNDS_CAPTURE --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "LookupGeneric1 ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed:
0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_LOOKUPS:_FUNDS_CAPTURE --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `FUN_APP_GENERIC_LOOKUP.csv ... added 1` and `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv ... added 1`, both with
`<CODE>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose LookupType + LookupCode + SetCode already exist would update that code: never send one.
- Code length: 15 characters loaded; longer codes were not tried (`--max-len LookupCode=15`). GUESS for longer codes.
- Creating a new lookup TYPE was not tested (the type CSVs are empty in the export).

## Worked example
First try `FSCRT_AM_GF_FL1` (type IBY_BANK_CHARGE_BEARER), ProcessId 100004743537691: refused, ChangeSinceLastRefresh
is required; 0 rows created. Second try `FSCRT_AM_GF_FL2` with ChangeSinceLastRefresh `N`: ProcessId 100004744494670;
after-export: 1 code and 1 translation added, 0 removed or changed. VERIFIED
