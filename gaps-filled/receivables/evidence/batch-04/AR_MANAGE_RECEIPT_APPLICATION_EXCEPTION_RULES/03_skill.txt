# Manage Receipt Application Exception Rules (AR_MANAGE_RECEIPT_APPLICATION_EXCEPTION_RULES): create a receipt application exception rule by FSM CSV import

## What it is and when to use
A receipt application exception rule tells Receivables what to do with small over- or under-payments when receipts
are applied (for example write off an overpayment under 10). Use this skill to create a NEW, inactive rule through the
setup task's FSM CSV import, with no screen work. It never changes an existing rule. Oracle has no public REST
resource for these rules: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new rule name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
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
1. None to create for a detail with Action `ACC` and no receivables activity. VERIFIED
2. A detail that writes off to an activity needs an existing receivables activity (ReceivablesTrxName) and business
   unit (BUName); this skill leaves both empty, like the seeded rule. GUESS for write-off details

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIPT_APPLICATION_EXCEPTION_RULES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 2 CSVs: `AR_APP_EXCEPTION_RULES.csv` (Name, SetCode, ActiveFlag, Description, StartDate, EndDate) and
`AR_APP_EXCEPTION_RULE_DTLS.csv` (the parent's Name and SetCode, SequenceNumber, Condition, Action, Amount, Percent,
UserReviewReqdFlag, ReceivablesTrxName, BUName, SetCode). VERIFIED Check that `<NAME>` is not already in
`AR_APP_EXCEPTION_RULES.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_APP_EXCEPTION_RULES.csv": [{"Name": "<NAME>", "SetCode": "<SET>", "ActiveFlag": "N",
   "Description": "<PREFIX> test exception rule", "StartDate": "<START>"}],
 "AR_APP_EXCEPTION_RULE_DTLS.csv": [{"AR_APP_EXCEPTION_RULES.Name": "<NAME>", "AR_APP_EXCEPTION_RULES.SetCode": "<SET>",
   "SetCode": "<SET>", "Condition": "OVERPAY_LESS", "Action": "ACC", "Amount": "5", "SequenceNumber": "1",
   "UserReviewReqdFlag": "N"}]}
```
- Condition `OVERPAY_LESS` and Action `ACC` are the codes on the seeded rule; other codes were not tried. VERIFIED
- `ActiveFlag` `N` keeps the test rule out of receipt processing. VERIFIED (N)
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
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_RECEIPT_APPLICATION_EXCEPTION_RULES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "ExceptionRule ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed:
0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIPT_APPLICATION_EXCEPTION_RULES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `AR_APP_EXCEPTION_RULES.csv ... added 1` and `AR_APP_EXCEPTION_RULE_DTLS.csv ... added 1`, both with
`<NAME>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len Name=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_EX1` (inactive; overpayment under 5 accepted): import ProcessId 100004743537876; after-export:
1 rule and 1 detail added, 0 removed or changed. VERIFIED
