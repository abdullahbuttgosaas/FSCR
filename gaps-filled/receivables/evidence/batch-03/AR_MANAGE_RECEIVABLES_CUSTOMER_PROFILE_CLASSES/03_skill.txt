# Manage Receivables Customer Profile Classes (AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES): create a customer profile class by FSM CSV import

## What it is and when to use
A customer profile class groups default credit, collection, statement and payment-term settings that are copied to
customer accounts and sites. Use this skill to create a NEW profile class through the setup task's FSM CSV import,
with no screen work. It never changes an existing class or any customer. Oracle has no public REST resource for
profile classes: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new profile class name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<COLLECTOR>` | an existing collector name (CollectorName) and its set (CollectorSetCode), copied from an existing row, for example `Default Collector` / `COMMON` |
| `<TERM>` | an existing receivables payment term name (StandardTermName) and its set (StandardTermSetCode) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. A collector must exist (task Manage Collectors). Take a CollectorName and CollectorSetCode from an existing row of
   `AR_CUSTOMER_PROFILE_CLASS.csv`. Naming it only links the class to it; the collector is not changed. VERIFIED
2. A payment term must exist (task Manage Receivables Payment Terms; FSCR ships a skill for it). Use one you created,
   or one named on an existing row. VERIFIED (a test term created in an earlier test)
3. A statement cycle is needed only if Statements is `Y` (see the Manage Statement Cycles gap skill). This skill sets
   Statements `N`. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 2 CSVs: `AR_CUSTOMER_PROFILE_CLASS.csv` (124 columns: Name, Description, Status, credit, statement,
dunning and discount flags, CollectorName, StandardTermName, StatementCycleName and their set codes ...) and
`AR_CUSTOMER_PROFILE_CLASS_AMT.csv` (amounts per currency; empty in the test environment). VERIFIED Check that `<NAME>`
is not already in `AR_CUSTOMER_PROFILE_CLASS.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_CUSTOMER_PROFILE_CLASS.csv": [{"Name": "<NAME>", "Description": "<PREFIX> test profile class",
   "AutoRecInclDisputedFlag": "N", "CreditBalanceStatements": "N", "CreditChecking": "N", "CreditItemsFlag": "N",
   "DiscountTerms": "N", "DisputedTransactionsFlag": "N", "DunningLetters": "N", "InterestCharges": "N",
   "MatchByAutoupdateFlag": "N", "OverrideTerms": "Y", "PrefContactMethod": "PRINT", "Statements": "N", "Status": "A",
   "Tolerance": "0", "CollectorName": "<COLLECTOR name>", "CollectorSetCode": "<COLLECTOR set>",
   "StandardTermName": "<TERM name>", "StandardTermSetCode": "<TERM set>"}]}
```
- Every flag in the example is `N` (except OverrideTerms `Y`), so the class switches on no credit check, statement,
  dunning or interest processing. VERIFIED
- Send no `AR_CUSTOMER_PROFILE_CLASS_AMT.csv` rows unless you need currency amounts (not tested).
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
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "CustomerProfileClass ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `AR_CUSTOMER_PROFILE_CLASS.csv ... added 1` with `<NAME>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose name (and set) already exists would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len Name=15`). GUESS for longer names.
- Assigning the class to a customer is customer data, not part of this skill.

## Worked example
Created `FSCRT_AM_GF_PC1` (collector Default Collector, a test payment term, all processing flags N): import ProcessId
100004743538201; after-export: 1 profile class added, 0 removed or changed. VERIFIED
