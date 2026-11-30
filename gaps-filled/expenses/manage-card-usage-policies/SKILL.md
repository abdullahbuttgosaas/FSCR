---
skill_id: "gosaas.gap-fills.expenses.manage-card-usage-policies"
name: "Manage Corporate Card Usage Policies (GoSaaS gap fill)"
description: "Add ONE corporate card usage limit (expense category + amount + tolerances) for ONE OWN test business unit (task Manage Corporate Card Usage Policies) through FSCR's setup-task CSV export and import, then prove it with a second export. Own test business units only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 05, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_CORPORATE_CARD_USAGE_POLICIES"
task_name: "Manage Corporate Card Usage Policies"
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
  - "Read-only exports and REST reads; one CSV import that adds one usage limit row for an own test business unit nobody uses. There is no delete by CSV: plan as if it stays."
---

# Manage Corporate Card Usage Policies (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no skill for this task. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
Corporate card usage policies set, per business unit and expense category, the amount above which card use gives a warning or an error. They are rows of `EXM_SUBMISSION_LIMIT.csv` (`ExpenseTypeCategoryCode`, `BuName`, `LimitAmount`, `WarningTolerancePerc`, `ErrorTolerancePerc`, `DisplayToUserFlag`). Categories seen: `MISC`, `MEALS`, `ENTERTAINMENT` and others (VERIFIED from the export; meaning of the columns GUESS from their names).
Use this skill on an **own test business unit** that has no row yet. A row for a real unit changes its people's card limits: never as a test.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it FIRST: mkdir -p "<RUN>"   then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"
       The check must print the OK line. (Run it only after mkdir: on a folder that does not exist it prints OK too and proves nothing.)
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU = the name of your OWN test business unit (starts with PREFIX), e.g. GAPFILL_AB_X1BU
CAT = the expense category code, e.g. MISC (read the codes used in the export, Step 1)
AMOUNT = the limit, e.g. 100;  WARN = warning tolerance percent, e.g. 10;  ERR = error tolerance percent, e.g. 20
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<BU>`, `<CAT>`, `<AMOUNT>`, `<WARN>`, `<ERR>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_CORPORATE_CARD_USAGE_POLICIES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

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
2. BU must have no usage limit row yet: Step 1 checks it.

## Step 1. Read-only export (files, row counts, BU check, category codes)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARD_USAGE_POLICIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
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
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_before/unz/EXM_SUBMISSION_LIMIT.csv" BuName=<BU> --must-be-zero
python -I -c "import csv,sys; print(sorted({r['ExpenseTypeCategoryCode'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))}))" "<RUN>/export_before/unz/EXM_SUBMISSION_LIMIT.csv"
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml` and `EXM_SUBMISSION_LIMIT.csv` (12 rows on our run; each test adds rows); `0 row(s) for BuName=<BU>`; then the list of category codes in use (it includes `MISC`). `STOP` = BU already has rows: pick another own test unit. If the file is empty on your environment, use `MISC` (VERIFIED accepted).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key EXM_SUBMISSION_LIMIT.csv=BuName \
  --row "EXM_SUBMISSION_LIMIT.csv|ExpenseTypeCategoryCode=<CAT>|BuName=<BU>|LimitAmount=<AMOUNT>|WarningTolerancePerc=<WARN>|ErrorTolerancePerc=<ERR>|DisplayToUserFlag=N"
```
Expect (VERIFIED): `EXM_SUBMISSION_LIMIT.csv: 1 row(s)`, then `ZIP: <path>`. The `--key` check STOPs if BU already has a row in the file or does not start with PREFIX. Leave the audit columns empty (VERIFIED: accepted).

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARD_USAGE_POLICIES --task-name "Manage Corporate Card Usage Policies" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Corporate Card Usage Limit Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step also when the import failed. There is no REST resource for card usage limits (none in Oracle's Expenses REST list: GUESS from the docs), so the export is the read-back.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARD_USAGE_POLICIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key EXM_SUBMISSION_LIMIT.csv=BuName+ExpenseTypeCategoryCode --expect EXM_SUBMISSION_LIMIT.csv=<BU>+<CAT>
```
`RESULT: PASS` (VERIFIED) = `EXM_SUBMISSION_LIMIT.csv` added 1 (`<BU>+<CAT>`), removed 0, changed 0.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Corporate Card Usage Policies**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Own test business units only (a row for an existing unit + category would update it).
2. Test rows stay (no delete by CSV); record them.
3. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse this unit.
| Step | Result |
|---|---|
| Business unit | own test unit `GAPFILL_AB_B15_BU1`; 0 usage rows before |
| Import | ProcessId 100004743493770: `MISC`, limit 100, warning 10, error 20; 1 row processed, 0 failed |
| Read back | `EXM_SUBMISSION_LIMIT.csv` 12 -> 13, added `GAPFILL_AB_B15_BU1+MISC`, compare PASS |
