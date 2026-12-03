# Manage Credit Case Folder Templates (ORA_AR_MANAGE_CREDIT_CASE_FOLDER_TEMPLATES): create a credit case folder template by FSM CSV import

## What it is and when to use
A credit case folder template lists the data points a credit analyst sees in a credit review, per review type and
credit classification. Use this skill to create a NEW, disabled template through the setup task's FSM CSV import
by copying an existing template and its data-point rows under a new name, with no screen work. It never changes an
existing template. The FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new template name (CfTemplateName), starting with `<PREFIX>`, at most 15 characters |
| `<SOURCE>` | an existing template name to copy, as in `ORA_AR_CM_CASE_FOLDER_TEMPLATE.csv` |
| `<DATE>` | start date, YYYY-MM-DD |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. The copy reuses the source template's data points by name. VERIFIED
2. The new template is created disabled (`EnabledFlag` N) and not default (`DefaultFlag` N), so no credit review
   picks it. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_AR_MANAGE_CREDIT_CASE_FOLDER_TEMPLATES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 4 CSVs: `ORA_AR_CM_CASE_FOLDER_TEMPLATE.csv` (the template), `ORA_RECEIVABLES_CREDIT_CASE_FOLDER_
TEMPLATE_DETAIL.csv` (its data points, keyed by `ORA_AR_CM_CASE_FOLDER_TEMPLATE.CfTemplateName`; a seeded template
has a few hundred rows), and `ORA_DATA_POINT.csv` + `_TRANSLATION` (the data point list, sent header only). VERIFIED

## Build rows
Make rows.json by copying `<SOURCE>` and its detail rows under `<NAME>` (one command):
```
python <SKILL_DIR>/scripts/copy_record_rows.py --export <RUN>/before/<zip> --key ORA_AR_CM_CASE_FOLDER_TEMPLATE.csv=CfTemplateName ORA_RECEIVABLES_CREDIT_CASE_FOLDER_TEMPLATE_DETAIL.csv=ORA_AR_CM_CASE_FOLDER_TEMPLATE.CfTemplateName --from "<SOURCE>" --to <NAME> --set ORA_AR_CM_CASE_FOLDER_TEMPLATE.csv:EnabledFlag=N ORA_AR_CM_CASE_FOLDER_TEMPLATE.csv:DefaultFlag=N "ORA_AR_CM_CASE_FOLDER_TEMPLATE.csv:Description=<NAME> test template" ORA_AR_CM_CASE_FOLDER_TEMPLATE.csv:StartDate=<DATE> --out <RUN>/rows.json
```
It prints how many rows it copied per CSV; note them for the read-back. VERIFIED
- Pick a `<SOURCE>` whose DefaultFlag is N, or keep the `DefaultFlag=N` setting above. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len CfTemplateName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_AR_MANAGE_CREDIT_CASE_FOLDER_TEMPLATES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "CaseFolderTemplate1 ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0" (detail rows are counted under the template). VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_AR_MANAGE_CREDIT_CASE_FOLDER_TEMPLATES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = template `added 1` and detail `added` the number copy_record_rows.py printed (288 for a seeded template);
`ORA_DATA_POINT.csv` added 0. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded. GUESS for longer.
- Keep EnabledFlag N: an enabled template for the same review type and classification could be picked by reviews.

## Worked example
Copied "Ad Hoc Review for Low Risk Customers" to `FSCRT_AM_GF_CF1` (disabled): import ProcessId 100004743562339;
after-export: 1 template and 288 detail rows added, 0 removed or changed. VERIFIED
