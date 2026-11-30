---
skill_id: "gosaas.gap-fills.expenses.manage-cash-advance-policies"
name: "Manage Cash Advance and Authorization Policies (GoSaaS gap fill)"
description: "Set cash advance options for ONE OWN test business unit (task Manage Cash Advance and Authorization Policies) through FSCR's setup-task CSV export and import, then prove it with a second export. Own test business units only, and only codes that unit does not have yet. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 04, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_CASH_ADVANCE_POLICIES"
task_name: "Manage Cash Advance and Authorization Policies"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds two rows for an own test business unit: option ENABLE_REQUEST_ADVANCES and setting NUMBER_OPEN_CASH_ADVANCES. Nobody uses the test unit. There is no delete by CSV: plan as if it stays."
---

# Manage Cash Advance and Authorization Policies (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
Cash advance and authorization policies are Expenses settings per business unit: options (`OptionCode` + `ValueCode`, for example `ENABLE_REQUEST_ADVANCES`, `ENABLE_APPLY_ADVANCES`, `ENABLE_PAYMTH_CASHADV`) and settings (`SettingCode` + `SettingValue`, for example `NUMBER_OPEN_CASH_ADVANCES`, `MAX_AMOUNT_ADVANCE_VALUE`) (VERIFIED from the export; meanings GUESS from the codes). The export holds the rows of every business unit that has Expenses settings.
Use this skill on an **own test business unit** (GoSaaS Common Features skill `test-business-unit`) that has no row for the codes you send. A row for a real unit, or for a code a unit already has, changes how that unit's people get cash advances: never as a test.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU = the name of your OWN test business unit (starts with PREFIX), e.g. GAPFILL_AB_X1BU
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<BU>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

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
   Expect (VERIFIED) `rc=0` and `[('<BU>', 'A', 'FUN_BUSINESS_UNIT')]`. `NOT FOUND` = make it first; do not go on. (`hcmBusinessUnitsLOV` gives HTTP 404 and `finBusinessUnitsLOV` HTTP 400 for this query: VERIFIED; use `organizations`.)
2. BU must have no Expenses rows yet: Step 1 counts them.

## Step 1. Read-only export (files, row counts, BU rows)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "
import csv,glob,os,sys
for f in sorted(glob.glob(sys.argv[1]+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
" "<RUN>/export_before/unz"
python -I -c "
import csv,sys
for f in ('EXM_SETUP_OPTION','EXM_CASH_ADV_SETUP_AND_POLICY','EXM_ORG_SETTING'):
    print(f, sum(1 for x in csv.DictReader(open(sys.argv[1]+'/'+f+'.csv',encoding='utf-8-sig')) if x['BuName']==sys.argv[2]), 'rows for BU')
" "<RUN>/export_before/unz" <BU>
```
Expect (VERIFIED): `ZIP written`; 4 files: `ASM_SETUP_CSV_METADATA.xml`, `EXM_CASH_ADV_SETUP_AND_POLICY.csv`, `EXM_ORG_SETTING.csv`, `EXM_SETUP_OPTION.csv` (55 / 73 / 55 rows on our first run; each test adds rows, so yours are higher); `0 rows for BU` three times. If BU already has a row for a code, do not send that code.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key EXM_SETUP_OPTION.csv=BuName --key EXM_ORG_SETTING.csv=BuName \
  --row "EXM_SETUP_OPTION.csv|BuName=<BU>|OptionCode=ENABLE_REQUEST_ADVANCES|ValueCode=Y" \
  --row "EXM_ORG_SETTING.csv|BuName=<BU>|SettingCode=NUMBER_OPEN_CASH_ADVANCES|SettingValue=1|SettingValueDecoded=1"
```
- **Put the option row in `EXM_SETUP_OPTION.csv`, not in `EXM_CASH_ADV_SETUP_AND_POLICY.csv`.** VERIFIED: a row in `EXM_CASH_ADV_SETUP_AND_POLICY.csv` was skipped (`A total of 0 rows were processed`, nothing created); the same row in `EXM_SETUP_OPTION.csv` was created and then shows in BOTH files of the export (they show the same data).
- The `--key ...=BuName` checks STOP if BU already has a row in that file or does not start with PREFIX.
- Expect (VERIFIED): `EXM_CASH_ADV_SETUP_AND_POLICY.csv: 0 row(s)`, `EXM_ORG_SETTING.csv: 1 row(s)`, `EXM_SETUP_OPTION.csv: 1 row(s)`, then `ZIP: <path>` (a local path inside RUN: safe to report). Leave the audit columns and `OtherOrgId` empty (VERIFIED: accepted).

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --task-name "Manage Cash Advance and Authorization Policies"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED, from our two tries together): `Business object: Cash Advance Setup and Policy. Status: Completed successfully` with `A total of 1 rows were processed. 0 rows of them failed` (the option row), `Business object: Expense Business Unit Setting. Status: Completed successfully` (the setting row; in our fresh test this object printed NO row-count line of its own: normal), `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. `read_import_log.py` judges only the LAST row total: Step 4 is the real proof that both rows exist.

## Step 4. Read back (second export and compare)
Run this step also when the import failed. Expenses settings have GET-only REST resources (`expenseSetupOptions`, `expenseOrganizationSettings`: GUESS whether they list a new unit), so the export is the read-back.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key EXM_CASH_ADV_SETUP_AND_POLICY.csv=BuName+OptionCode --key EXM_SETUP_OPTION.csv=BuName+OptionCode \
  --key EXM_ORG_SETTING.csv=BuName+SettingCode \
  --expect EXM_SETUP_OPTION.csv=<BU>+ENABLE_REQUEST_ADVANCES --expect EXM_ORG_SETTING.csv=<BU>+NUMBER_OPEN_CASH_ADVANCES
```
`RESULT: PASS` (VERIFIED) = `EXM_SETUP_OPTION.csv` and `EXM_CASH_ADV_SETUP_AND_POLICY.csv` each added 1 (`<BU>+ENABLE_REQUEST_ADVANCES`), `EXM_ORG_SETTING.csv` added 1 (`<BU>+NUMBER_OPEN_CASH_ADVANCES`), removed 0 and changed 0 everywhere. Rows others add meanwhile also show as "added".

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Cash Advance and Authorization Policies**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Own test business units only, and only codes the unit does not have (a row for an existing unit + code would update it).
2. The same files hold other Expenses settings (card submission policies, terms and conditions): run imports of these tasks one after the other.
3. Test rows stay (no delete by CSV); record them.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse this unit.
| Step | Result |
|---|---|
| Business unit | own test unit `GAPFILL_AB_B15_BU1` (REST organizations: A, FUN_BUSINESS_UNIT); 0 Expenses rows before |
| Try 1 (option row in `EXM_CASH_ADV_SETUP_AND_POLICY.csv`) | ProcessId 100004743492734: setting row created (73 -> 74), option row skipped (0 rows) |
| Try 2 (option row in `EXM_SETUP_OPTION.csv`) | ProcessId 100004743494963: 1 row processed, 0 failed; option rows 55 -> 56 in both option files; compare PASS |
