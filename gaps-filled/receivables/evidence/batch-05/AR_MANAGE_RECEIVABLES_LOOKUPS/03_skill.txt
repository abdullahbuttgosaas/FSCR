# Manage Receivables Lookups (AR_MANAGE_RECEIVABLES_LOOKUPS): create a Receivables lookup type and code by FSM CSV import

## What it is and when to use
Receivables lookups are lists of values (lookup types with their codes). Use this skill to create a NEW lookup type
with one code through the setup task's FSM CSV import, with no screen work. It never changes an existing type.
This task's export does not list the new type (its export filter returned 0 types before and after), so the
read-back is the REST resource `standardLookups`. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<TYPE>` | the new lookup type (LookupType), starting with `<PREFIX>`, upper case, at most 15 characters |
| `<CODE>` | the new code, for example `C1` |
| `<MODULE_ID>` | the module ID read live in Prerequisites |
| `<DATE>` | start date, YYYY-MM-DD |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. Read the Receivables module ID live (a lookup type must have one; leaving it empty fails with "JBO-27014:
   Attribute ModuleId in LookupTypeEO is required"):
   ```
   python <SKILL_DIR>/scripts/rest_read.py --fscr-root . /fscmRestApi/resources/11.13.18.05/standardLookups --q "LookupType=ORA_AR_SRC_RULES" --fields LookupType,ModuleId
   ```
   Use its `ModuleId` as `<MODULE_ID>`. VERIFIED A `ModuleKey` of `AR` does not fill ModuleId. VERIFIED
2. Check `<TYPE>` is new: the same command with `--q "LookupType=<TYPE>"` must show count=0. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_LOOKUPS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 4 CSVs: `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv` (+`_TRANSLATION`) and `FUN_APP_GENERIC_LOOKUP.csv`
(+`_TRANSLATION`). VERIFIED All four were empty in the export tried; that is normal for this task.

## Build rows
Write `<RUN>/rows.json`:
```json
{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv": [{"LookupType": "<TYPE>", "ViewApplicationId": "0",
   "CustomizationLevel": "U", "Meaning": "<TYPE> test type", "Description": "<TYPE> test lookup type",
   "ModuleId": "<MODULE_ID>", "ChangeSinceLastRefresh": "N", "RestAccessSecured": "N"}],
 "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv": [{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.LookupType": "<TYPE>",
   "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.ViewApplicationId": "0", "LookupType": "<TYPE>", "ViewApplicationId": "0",
   "Meaning": "<TYPE> test type", "Description": "<TYPE> test lookup type", "Language": "US", "SourceLang": "US",
   "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP.csv": [{"LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0",
   "SetCode": "COMMON", "Meaning": "<TYPE> test code", "Description": "<TYPE> test code", "EnabledFlag": "Y",
   "StartDateActive": "<DATE>", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv": [{"FUN_APP_GENERIC_LOOKUP.LookupType": "<TYPE>",
   "FUN_APP_GENERIC_LOOKUP.LookupCode": "<CODE>", "FUN_APP_GENERIC_LOOKUP.ViewApplicationId": "0",
   "FUN_APP_GENERIC_LOOKUP.SetCode": "COMMON", "LookupType": "<TYPE>", "LookupCode": "<CODE>",
   "ViewApplicationId": "0", "Meaning": "<TYPE> test code", "Description": "<TYPE> test code", "Language": "US",
   "SourceLang": "US", "ChangeSinceLastRefresh": "N"}]}
```
- `CustomizationLevel` U = user-defined (can be changed later on the screen). VERIFIED
- `ChangeSinceLastRefresh` N is required on all four rows (JBO-27014 otherwise, seen on the funds capture lookups
  task with the same CSVs). VERIFIED
- `<MODULE_ID>` is the one place an ID is sent: read it live each time, never copy it from an example. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len LookupType=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_LOOKUPS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "LookupTypeGeneric1 ... 0 rows of them failed", "LookupGeneric1 ... 0 rows of them failed" and "Total
Objects Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_LOOKUPS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
This task's after-export does NOT show the new type, so the compare prints "no rows were added" and "RESULT: CHECK
FAILED": for this task both lines are expected and are NOT the pass test. VERIFIED Pass = the REST read shows the type with `<MODULE_ID>`:
```
python <SKILL_DIR>/scripts/rest_read.py --fscr-root . /fscmRestApi/resources/11.13.18.05/standardLookups --q "LookupType=<TYPE>" --fields LookupType,Meaning,ModuleId
```
count=1 with your Meaning. VERIFIED (Run the compare anyway: it must show "removed or changed 0" everywhere.) If the REST read shows count=0, read the import log with `log_summary.py`, fix one thing, and
try again with a new type (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Type length: 15 characters loaded. GUESS for longer.
- Which module the setup task itself filters on is unknown, so the type may not show on this task's screen; it is
  visible under Manage Standard Lookups. GUESS (screen not checked)

## Worked example
Created type `FSCRT_AM_GF_RL1` with code C1: import ProcessId 100004743560877 refused it (ModuleId empty); the second
import (ProcessId 100004743563157) with ModuleId read live succeeded; REST read-back count=1. VERIFIED
