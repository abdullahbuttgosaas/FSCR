---
skill_id: "gosaas.gap-fills.expenses.link-corporate-expense-policies"
name: "Link Corporate Expense Policies (GoSaaS gap fill)"
description: "Link a corporate expense policy web page to ONE OWN test business unit (business-unit option ENABLE_TA_URL = Y + setting TERMS_AGREEMENTS_URL = the link). The task itself has no CSV (flag N): the two rows go through the CSV package of Manage Cash Advance and Authorization Policies. Own test business units only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 07, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_LINK_CORPORATE_EXPENSE_POLICIES"
task_name: "Link Corporate Expense Policies"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import: one option row and one setting row for an own test business unit nobody uses. There is no delete by CSV: plan as if they stay."
---

# Link Corporate Expense Policies (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no skill for this task. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
The corporate policy link that people open from the Expenses work area is a web address (URL) kept per business unit in two rows:
- option `ENABLE_TA_URL` = `Y` in `EXM_SETUP_OPTION.csv` (turns the link on),
- setting `TERMS_AGREEMENTS_URL` = the link in `EXM_ORG_SETTING.csv`.
VERIFIED: both codes exist on the environment (an all-units row of each is set), and both rows load for an own test unit and read back. GUESS: that these two codes are what the page "Link Corporate Expense Policies" saves (Oracle's guide "Modify Terms and Agreements" puts the corporate policy URL check box and URL field on the system options page; no other EXM code for a policy link was found; the page itself was not opened).
The task's own export is refused (`CSVExportImportSupportedFlag` N, no ZIP: VERIFIED) and no REST resource was found for it. The rows load through the package of **Manage Cash Advance and Authorization Policies** (business-unit settings). VERIFIED.
Use this skill on an **own test business unit** with no link rows yet. A row for a real unit changes the link its people see: never as a test. Use a link that goes nowhere for tests, e.g. `https://example.invalid/...` (a reserved name that never resolves).

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it FIRST: mkdir -p "<RUN>"   then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"
       The check must print the OK line. (Run it only after mkdir: on a folder that does not exist it prints OK too and proves nothing.)
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU  = the name of your OWN test business unit (starts with PREFIX), e.g. GAPFILL_AB_X1BU
URL = the policy link (https, no "|"); for a test: https://example.invalid/<prefix-in-lower-case>-policy1
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<BU>`, `<URL>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing settings may hold people's e-mail addresses or company links: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written for Steps 1 or 4, run that export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run Step 4; if your rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An own test business unit BU (GoSaaS Common Features skill `test-business-unit`). Check it (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" /hcmRestApi/resources/11.13.18.05/organizations --query "q=Name='<BU>'" --query onlyData=true --no-open-browser --output "<RUN>/bu.json" > "<RUN>/bu.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([(i.get('Name'),i.get('Status'),i.get('ClassificationCode')) for i in d['items']] or 'NOT FOUND')" "<RUN>/bu.json"
```
   Expect (VERIFIED) `rc=0` and `[('<BU>', 'A', 'FUN_BUSINESS_UNIT')]`. `NOT FOUND` = make it first; do not go on. Run `rest_call.py` **without** `-I` (FSCR sign-in needs packages from the user site on Windows). To look at an error safely: `sed -E 's#https?://[^ "]+#<URL>#g' "<RUN>/bu.out" | tail -3`.
2. BU must have no `ENABLE_TA_URL` option and no `TERMS_AGREEMENTS_URL` setting yet: Step 1 checks it.

## Check: the task itself has no CSV (read only, optional)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_LINK_CORPORATE_EXPENSE_POLICIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/own_task_export" > "<RUN>/own_task_export.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP (expected for this task: do not retry)'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/own_task_export"
grep -o "CSVExportImportSupportedFlag: N" "<RUN>/own_task_export.out"
```
Expect (VERIFIED): `NO ZIP (expected for this task: do not retry)` and `CSVExportImportSupportedFlag: N`. Do not retry it.

## Step 1. Read-only export (business-unit settings) and BU check
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_before/unz/EXM_SETUP_OPTION.csv" BuName=<BU> OptionCode=ENABLE_TA_URL --must-be-zero
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_before/unz/EXM_ORG_SETTING.csv" BuName=<BU> SettingCode=TERMS_AGREEMENTS_URL --must-be-zero
```
Expect (VERIFIED): `ZIP written` (files `EXM_CASH_ADV_SETUP_AND_POLICY.csv`, `EXM_ORG_SETTING.csv`, `EXM_SETUP_OPTION.csv` and the metadata XML) and `0 row(s) ...` twice. `STOP` = BU already has link rows: pick another own test unit.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --row "EXM_SETUP_OPTION.csv|BuName=<BU>|OptionCode=ENABLE_TA_URL|ValueCode=Y" \
  --row "EXM_ORG_SETTING.csv|BuName=<BU>|SettingCode=TERMS_AGREEMENTS_URL|SettingValue=<URL>|SettingValueDecoded=<URL>"
```
Expect (VERIFIED): `EXM_CASH_ADV_SETUP_AND_POLICY.csv: 0 row(s)`, `EXM_ORG_SETTING.csv: 1 row(s)`, `EXM_SETUP_OPTION.csv: 1 row(s)`, then `ZIP: <path>`. Put the option row in `EXM_SETUP_OPTION.csv` (VERIFIED). No `--key ...=BuName` here: an own test unit may already hold other settings; the Step 1 checks (unit + code) are the right ones.

## Step 3. Import
Approval: the person must approve the environment, the task, BU and URL before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --task-name "Manage Cash Advance and Authorization Policies" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Cash Advance Setup and Policy. Status: Completed successfully` with `A total of 1 rows were processed. 0 rows of them failed` (the option row), `Business object: Expense Business Unit Setting. Status: Completed successfully` (the setting row; it prints no row-count line of its own), `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. Step 4 is the real proof.

## Step 4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key EXM_CASH_ADV_SETUP_AND_POLICY.csv=BuName+OptionCode --key EXM_SETUP_OPTION.csv=BuName+OptionCode \
  --key EXM_ORG_SETTING.csv=BuName+SettingCode \
  --expect EXM_SETUP_OPTION.csv=<BU>+ENABLE_TA_URL --expect EXM_ORG_SETTING.csv=<BU>+TERMS_AGREEMENTS_URL
```
`RESULT: PASS` (VERIFIED) = `EXM_SETUP_OPTION.csv` and `EXM_CASH_ADV_SETUP_AND_POLICY.csv` each added 1 (`<BU>+ENABLE_TA_URL`: the two files show the same data), `EXM_ORG_SETTING.csv` added 1 (`<BU>+TERMS_AGREEMENTS_URL`), removed 0 and changed 0 everywhere. Rows others add meanwhile also show as "added".
Optional value check (prints only Y/N, never the value of other rows):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; r=[x for x in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if x['BuName']==sys.argv[2] and x['SettingCode']=='TERMS_AGREEMENTS_URL']; print('URL stored as sent:', 'Y' if len(r)==1 and r[0]['SettingValue']==sys.argv[3] else 'N')" "<RUN>/export_after/unz/EXM_ORG_SETTING.csv" <BU> "<URL>"
```
Expect (VERIFIED): `URL stored as sent: Y`.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Link Corporate Expense Policies**; the link shows in the Expenses work area for people of BU. GUESS (not opened by the agent)

## Rules and limits
1. Own test business units only, and only a unit with no link rows (a row for an existing unit + code would update it). Never change the all-units row (empty `BuName`): it is the link every unit without its own row uses.
2. `EXM_ORG_SETTING` / `EXM_SETUP_OPTION` are shared with other Expenses business-unit tasks (cash advance, card policies, terms): run those imports one after the other.
3. Test rows stay (no delete by CSV). Record them.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Own task export | refused: `CSVExportImportSupportedFlag: N`, no ZIP |
| Steps 1-4 | own test unit `GAPFILL_AB_B15_BU3`, URL `https://example.invalid/gapfill-ab-e7-policy1`, ProcessId 100004743500477; options 61 -> 62, settings 82 -> 83, compare PASS |
