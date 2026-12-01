# Manage Application Rule Sets (AR_MANAGE_APPLICATION_RULE_SETS): create an application rule set by FSM CSV import

## What it is and when to use
An application rule set decides in which order a receipt or credit pays the parts of an invoice (lines, tax,
freight, charges) and how over-application is handled. Use this skill to create a NEW rule set through the setup
task's FSM CSV import, with no screen work. It never changes an existing rule set. Oracle has no public REST resource
for application rule sets: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new rule set name (RuleSetName), starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<MODEL>` | an existing rule set to copy the structure from, for example the seeded `Line And Tax Prorate` |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. A rule set is stand-alone (no reference data set column). VERIFIED
2. Copy the structure of `<MODEL>` from the export: its rules (AR_APPLICATION_RULE.csv) and their details
   (AR_APPLICATION_RULE_DETAIL.csv). A rule set needs one rule per line type plus an "Overapplication Rule" row
   (OverappFlag `Y`), like every seeded set. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_APPLICATION_RULE_SETS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `AR_APPLICATION_RULE_SET.csv` (RuleSetName, FreezeFlag, Description),
`AR_APPLICATION_RULE.csv` (AR_APPLICATION_RULE_SET.RuleSetName, RuleName, OverappFlag, RuleSequence) and
`AR_APPLICATION_RULE_DETAIL.csv` (AR_APPLICATION_RULE_SET.RuleSetName, AR_APPLICATION_RULE.RuleName, TaxTreatment,
LineType, RoundingCorrectionFlag). VERIFIED Check that `<NAME>` is not already in `AR_APPLICATION_RULE_SET.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_APPLICATION_RULE_SET.csv": [{"RuleSetName": "<NAME>", "FreezeFlag": "N",
   "Description": "<PREFIX> test application rule set"}],
 "AR_APPLICATION_RULE.csv": [
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "RuleName": "Line", "OverappFlag": "N", "RuleSequence": "1"},
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "RuleName": "Freight", "OverappFlag": "N", "RuleSequence": "2"},
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "RuleName": "Charges", "OverappFlag": "N", "RuleSequence": "3"},
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "RuleName": "Overapplication Rule", "OverappFlag": "Y", "RuleSequence": "4"}],
 "AR_APPLICATION_RULE_DETAIL.csv": [
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "AR_APPLICATION_RULE.RuleName": "Line", "TaxTreatment": "PRORATE", "LineType": "LINE", "RoundingCorrectionFlag": "Y"},
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "AR_APPLICATION_RULE.RuleName": "Freight", "TaxTreatment": "NONE", "LineType": "FREIGHT", "RoundingCorrectionFlag": "Y"},
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "AR_APPLICATION_RULE.RuleName": "Charges", "TaxTreatment": "NONE", "LineType": "CHARGES", "RoundingCorrectionFlag": "Y"},
  {"AR_APPLICATION_RULE_SET.RuleSetName": "<NAME>", "AR_APPLICATION_RULE.RuleName": "Overapplication Rule", "TaxTreatment": "PRORATE", "LineType": "LINE", "RoundingCorrectionFlag": "Y"}]}
```
- The example copies the seeded "Line And Tax Prorate" set (4 rules, 4 details). To copy another set, take its rows
  from the export and change only the RuleSetName columns. VERIFIED
- `FreezeFlag` `N` keeps the new set editable; seeded sets are frozen (`Y`). VERIFIED (N)
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len RuleSetName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_APPLICATION_RULE_SETS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "ApplicationRuleSet ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". The log counts only the set; the compare shows the rule and detail rows. VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_APPLICATION_RULE_SETS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `AR_APPLICATION_RULE_SET.csv ... added 1`, `AR_APPLICATION_RULE.csv ... added 4` and
`AR_APPLICATION_RULE_DETAIL.csv ... added 4` (for the example), all with `<NAME>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose name (and set) already exists would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len RuleSetName=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_AR1` (copy of Line And Tax Prorate, not frozen): import ProcessId 100004743490229;
after-export: 1 set, 4 rules and 4 details added, 0 removed or changed. VERIFIED
