# Manage Receivables Distribution Sets (AR_MANAGE_RECEIVABLES_DISTRIBUTION_SETS): create a Receivables distribution set by FSM CSV import

## What it is and when to use
A distribution set splits a miscellaneous receipt across revenue accounts by percentage, in one business unit.
Use this skill to create a NEW, inactive set with one 100% line through the setup task's FSM CSV import, with no
screen work. It never changes an existing set. The FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new set name, starting with `<PREFIX>`, at most 15 characters |
| `<BU>` | a Receivables business unit name, from the activities export |
| `<LEDGER>` | the ledger (SOBName) used with that business unit in the activities export |
| `<SEGMENTS>` | the account segment values, see Prerequisites |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. Business unit and ledger: take them from the read-only export of task `AR_MANAGE_RECEIVABLES_ACTIVITIES`
   (`AR_RECEIVABLES_ACTIVITY.csv`, columns BuName and SOBName): pick a row and use its BuName as `<BU>` and its
   SOBName as `<LEDGER>`. Do NOT use the business unit's primary ledger from `finBusinessUnitsLOV`: it can be a
   different ledger with no revenue accounts. VERIFIED Then read the ledger's chart live by REST:
   ```
   python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_ACTIVITIES --data --wait-seconds 900 --output-dir <RUN>/activities --no-open-browser
   python <SKILL_DIR>/scripts/rest_read.py --fscr-root . /fscmRestApi/resources/11.13.18.05/ledgersLOV --q "Name='<LEDGER>'" --fields Name,ChartOfAccountsId
   ```
   Keep ChartOfAccountsId for the next step. VERIFIED
2. A revenue account, read live by REST (filter locally by your chart, because a q filter on segment columns was
   refused with HTTP 400):
   ```
   python <SKILL_DIR>/scripts/rest_read.py --fscr-root . /fscmRestApi/resources/11.13.18.05/accountCombinationsLOV --q "AccountType=R;EnabledFlag=Y" --limit 100
   ```
   Take a row whose `_CHART_OF_ACCOUNTS_ID` equals your ChartOfAccountsId. Its segment columns, in chart order,
   give `<SEGMENTS>`. VERIFIED (chart with 7 segments) If no row has your chart, pick another
   BuName/SOBName pair from the activities export and try again.

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_DISTRIBUTION_SETS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 2 CSVs: `AR_DISTRIBUTION_SET.csv` (BuName, DistributionSetName, Description, Status,
TotalPercentDistribution) and `AR_DISTRIBUTION_SET_LINE.csv` (keyed by the set's BuName and name; SOBName, BuName,
PercentDistribution, DistCcidSegments, Description). Both may be empty in your export; that is normal. VERIFIED

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_DISTRIBUTION_SET.csv": [{"BuName": "<BU>", "DistributionSetName": "<NAME>",
   "Description": "<NAME> test set", "Status": "I", "TotalPercentDistribution": "100"}],
 "AR_DISTRIBUTION_SET_LINE.csv": [{"AR_DISTRIBUTION_SET.BuName": "<BU>",
   "AR_DISTRIBUTION_SET.DistributionSetName": "<NAME>", "SOBName": "<LEDGER>", "BuName": "<BU>",
   "PercentDistribution": "100", "DistCcidSegments": "<SEGMENTS>", "Description": "<NAME> test line"}]}
```
- `<SEGMENTS>` is the segment values joined by a line break (JSON `\n`), in chart order, then padded with empty
  values to 30 slots, for example `"V1\nV2\nV3\nV4\nV5\nV6\nV7"` followed by 23 more `\n`. This is the same form
  the Receivables activities export uses for its Ccidsegments column. VERIFIED
- `Status` I creates the set inactive. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len DistributionSetName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_DISTRIBUTION_SETS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "DistributionSet ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_DISTRIBUTION_SETS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = set and line CSVs each `added 1` with `<NAME>`. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded. GUESS for longer.
- Lines must add up to 100 percent. VERIFIED (one 100% line)
- Business unit, ledger and account values are read live each time; never copy them from an example.

## Worked example
Created `FSCRT_AM_GF_DS1` (inactive, one 100% revenue line): import ProcessId 100004743560957; after-export: 1 set
and 1 line added, 0 removed or changed. VERIFIED
