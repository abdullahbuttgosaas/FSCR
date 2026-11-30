---
skill_id: "gosaas.gap-fills.expenses.manage-personal-expense"
name: "Manage Personal Expense Categorization (GoSaaS gap fill)"
description: "Mark ONE own (test) corporate card expense type code as personal (task Manage Personal Expense Categorization) through FSCR's setup-task CSV export and import, then prove it with a second export. New rows for own codes only; never change a seeded row. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 03, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_EXM_MANAGE_PERSONAL_EXPENSE"
task_name: "Manage Personal Expense Categorization"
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
  - "Read-only exports and REST reads; one CSV import that adds one personal-expense row for an own test card expense type code. Card transactions with that code would be treated as personal (no real card transaction uses a test code). There is no delete by CSV: plan as if it stays."
---

# Manage Personal Expense Categorization (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
Personal expense categorization says which corporate card expense types (lookup `EXM_CARD_EXPENSE_TYPE`, for example BAR, GIFT, MOVIE) and merchant category codes (lookup `ORA_EXM_MCC_CODES`) are personal, so their card charges are flagged personal (VERIFIED from the export: 93 seeded rows, all `PersonalFlag` Y). (Effect on card transactions: GUESS from the column names.)
Use this skill to add a row for **your own test card expense type code**, made first with the Manage Corporate Card Expense Types skill. Never send a row for a seeded or real code: a row with an existing LookupType + LookupCode would update it, and a new row for a real code changes how real card charges are treated.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
CARDCODE = your OWN code of lookup type EXM_CARD_EXPENSE_TYPE (starts with PREFIX), made before with the
           Manage Corporate Card Expense Types skill, e.g. GAPFILL_AB_X1. It is the row's key (with the type).
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<CARDCODE>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_EXM_MANAGE_PERSONAL_EXPENSE --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An own code CARDCODE in lookup type `EXM_CARD_EXPENSE_TYPE` (task Manage Corporate Card Expense Types; GoSaaS skill `manage-corporate-card-expense-types`). Check it exists (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/EXM_CARD_EXPENSE_TYPE/child/lookupCodes" --query "q=LookupCode='<CARDCODE>'" --query onlyData=true --no-open-browser --output "<RUN>/chk_CARDCODE.json" > "<RUN>/chk_CARDCODE.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([(i['LookupCode'],i['EnabledFlag']) for i in d['items']] or 'NOT FOUND')" "<RUN>/chk_CARDCODE.json"
```
   `rc=0` and `[('<CARDCODE>', 'Y')]` = it exists (VERIFIED). `NOT FOUND` = make it first with that skill; do not go on.
2. CARDCODE must have no personal row yet: Step 1 checks it.

## Step 1. Read-only export (files, row counts, CARDCODE free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_EXM_MANAGE_PERSONAL_EXPENSE --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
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
rows=list(csv.DictReader(open(sys.argv[1]+'/ORA_EXM_PERSONAL_EXPENSE.csv',encoding='utf-8-sig')))
print(sorted({r['LookupType'] for r in rows}))
print('CARDCODE TAKEN: it already has a row; pick another own code' if any(r['LookupType']=='EXM_CARD_EXPENSE_TYPE' and r['LookupCode']==sys.argv[2] for r in rows) else 'CARDCODE FREE')
" "<RUN>/export_before/unz" <CARDCODE>
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml` and `ORA_EXM_PERSONAL_EXPENSE.csv` (93 rows on our first run; each test adds 1); the types `['EXM_CARD_EXPENSE_TYPE', 'ORA_EXM_MCC_CODES']`; `CARDCODE FREE`.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_EXM_PERSONAL_EXPENSE.csv=LookupCode \
  --row "ORA_EXM_PERSONAL_EXPENSE.csv|LookupType=EXM_CARD_EXPENSE_TYPE|LookupCode=<CARDCODE>|PersonalFlag=Y"
```
Expect (VERIFIED): `ORA_EXM_PERSONAL_EXPENSE.csv: 1 row(s)`, then `ZIP: <path>` (a local path inside RUN: safe to report). The builder's `--key` names only `LookupCode`: it STOPs if that code already has a row under ANY type, or does not start with PREFIX (stricter than the real key LookupType + LookupCode, which Step 4 uses; an own PREFIX code exists only under `EXM_CARD_EXPENSE_TYPE`, so this is fine). Leave the audit columns and `SeedDataSource` empty (VERIFIED: accepted).

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_EXM_MANAGE_PERSONAL_EXPENSE --task-name "Manage Personal Expense Categorization"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Personal Expense Categorization. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step also when the import failed: it proves whether anything changed. There is no REST resource for these rows (GUESS: none in Oracle's 26D REST list), so the export is the read-back.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_EXM_MANAGE_PERSONAL_EXPENSE --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_EXM_PERSONAL_EXPENSE.csv=LookupType+LookupCode \
  --expect ORA_EXM_PERSONAL_EXPENSE.csv=EXM_CARD_EXPENSE_TYPE+<CARDCODE>
```
`RESULT: PASS` (VERIFIED) = added 1 (`EXM_CARD_EXPENSE_TYPE+<CARDCODE>`), removed 0, changed 0.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Personal Expense Categorization**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Only own test codes. Never send a seeded or real code, never change `PersonalFlag` of an existing row.
2. The key is LookupType + LookupCode: one row per code. Test rows stay (no delete by CSV); record them.
3. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisite | own card expense type code `GAPFILL_AB_E1_CET1` (REST: found, enabled) |
| Export before | 2 files; 93 rows; CARDCODE FREE |
| Import | ProcessId 100004743494530: 1 row processed, 0 failed |
| Export after | 93 -> 94; compare PASS (only `EXM_CARD_EXPENSE_TYPE+GAPFILL_AB_E1_CET1` added) |
