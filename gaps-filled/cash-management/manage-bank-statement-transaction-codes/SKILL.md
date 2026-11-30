---
skill_id: "gosaas.gap-fills.cash-management.manage-bank-statement-transaction-codes"
name: "Manage Bank Statement Transaction Codes (GoSaaS gap fill)"
description: "Create a NEW bank statement transaction code (task Manage Bank Statement Transaction Codes) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 01, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES"
task_name: "Manage Bank Statement Transaction Codes"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new transaction code. No statement uses it. No delete by CSV."
---

# Manage Bank Statement Transaction Codes (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A bank statement transaction code says what a line on a bank statement is (for example a check, a fee, a transfer). Each code has a transaction type (`TrxType`, for example CHK, MSC, BKF). Parse rules, transaction creation rules and reconciliation use these codes.
Use this skill to **add a new code**. A new code changes nothing until a statement line carries it. Never send an existing code (the export lists code + type; the builder in Step 2 is stricter and refuses NAME if it exists with any type). There is no REST resource for these codes (VERIFIED: guessed names `cashBankStatementTransactionCodes`, `cashTransactionCodes`, `bankStatementTransactionCodes` give HTTP 404), so the second export is the read-back.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the new code: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_TC1 (VERIFIED: names of 17 and 18 characters were accepted; the maximum length is not known).
TYPE = the transaction type code. MSC (miscellaneous) in the worked example; other types seen in the export: CHK, BKF.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
None. Step 1 proves NAME is free.

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['TrxCode', 'TrxType']) for r in csv.DictReader(open(d+'/CE_BANK_TRANSACTION_CODE.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME> <TYPE>
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml`, `CE_BANK_TRANSACTION_CODE.csv` (12 columns); a row count (it grows with every test code, because test codes stay); `NAME FREE`. Read the types already used (only the TrxType column) if you need another type:
```bash
python -I -c "import csv,sys,collections; print(collections.Counter(r['TrxType'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))))" "<RUN>/export_before/unz/CE_BANK_TRANSACTION_CODE.csv"
```

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key CE_BANK_TRANSACTION_CODE.csv=TrxCode \
  --row "CE_BANK_TRANSACTION_CODE.csv|TrxCode=<NAME>|TrxType=<TYPE>|SeededFlag=N|Description=<NAME> test code"
```
`Domain`, `Family`, `SubFamily` (ISO 20022 codes) and audit columns stay empty (VERIFIED). Expect `CE_BANK_TRANSACTION_CODE.csv: 1 row(s)` and `ZIP: ...`.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES --task-name "Manage Bank Statement Transaction Codes" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED): `Business object: Bank Transaction Code. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, totals 1 / 1 / 0, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key CE_BANK_TRANSACTION_CODE.csv=TrxCode+TrxType \
  --expect CE_BANK_TRANSACTION_CODE.csv=<NAME>+<TYPE>
```
`RESULT: PASS` (VERIFIED) = added 1 (`<NAME>+<TYPE>`), removed 0, changed 0.

## Rules and limits
1. New codes only; never change seeded codes (`SeededFlag=Y`) or others' codes.
2. Real bank statement codes are short (often 3 digits from the bank's format, e.g. BAI2). A PREFIX test code is longer on purpose so it never matches a real statement line.
3. Test codes stay (no CSV delete).
4. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 2 files; 14 rows; NAME FREE |
| New code | `GAPFILL_AB_C1_TC1`, type MSC |
| Import | ProcessId 100004743505101: 1 row processed, 0 failed (ProcessIds are not in time order) |
| Export after | 14 -> 15 (your counts will be higher); compare RESULT: PASS |
