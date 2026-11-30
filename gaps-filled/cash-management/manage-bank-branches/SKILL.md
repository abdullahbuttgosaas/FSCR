---
skill_id: "gosaas.gap-fills.cash-management.manage-bank-branches"
name: "Manage Bank Branches (GoSaaS gap fill)"
description: "Create a NEW branch on your own test bank (task Manage Bank Branches) through FSCR's setup-task CSV export and import, then prove it with a second export and REST cashBankBranches. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 01, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_BANK_BRANCHES"
task_name: "Manage Bank Branches"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new branch under an own test bank. No bank account is made. No delete by CSV."
---

# Manage Bank Branches (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A bank branch belongs to one bank (bank name + home country) and has a branch number (for US: the 9-digit routing number). Bank accounts are opened at a branch.
Use this skill to **add a new branch to your own test bank**. Never add a branch to a real bank and never send an existing branch name for the same bank (it would update it). Read-back: a second export and REST `cashBankBranches` (GET; VERIFIED). REST `cashBankBranches` also supports POST (describe shows `create`); this skill uses the CSV route.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BANK = an existing bank that is your own test bank (PREFIX name), made with skill manage-banks.
COUNTRY = BANK's home country (two-letter ISO code).
NAME = the new branch name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_BR1.
BRNUM = the branch number. For US: 9 digits that pass the routing check digit
        (3*(d1+d4+d7) + 7*(d2+d5+d8) + (d3+d6+d9) must end in 0), e.g. 123456780. Use a made-up number, not a real bank's.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_BANK_BRANCHES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. BANK exists and is yours. Check by REST (prints `count 1` when it exists):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/cashBanks" \
  --query "q=BankName='<BANK>'" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/rest_bank.json"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('count', d.get('count')); [print({k:v for k,v in i.items() if k in sys.argv[2].split(',')}) for i in d['items']]" "<RUN>/rest_bank.json" BankName,CountryName
```
   `count 0`: make BANK first with skill `<GAPS>/cash-management/manage-banks/SKILL.md` (task CE_MANAGE_BANKS). Never use a bank that is not yours.

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_BRANCHES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['BankName', 'BankBranchName']) for r in csv.DictReader(open(d+'/BANK_BRANCH.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <BANK> <NAME>
```
Expect (VERIFIED): `ZIP written`; 3 files: `ASM_SETUP_CSV_METADATA.xml`, `BANK_BRANCH.csv` and `CE_BRANCH_INFORMATION.csv` (24 columns each, same row count; the count grows with every test branch, because test branches stay); `NAME FREE`.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key BANK_BRANCH.csv=BankBranchName \
  --row "BANK_BRANCH.csv|BankHomeCountry=<COUNTRY>|BankName=<BANK>|BankBranchName=<NAME>|BranchNumber=<BRNUM>|Description=<NAME> test branch"
```
Put the row in `BANK_BRANCH.csv` only; `CE_BRANCH_INFORMATION.csv` stays header only (VERIFIED: Oracle fills it; the after-export shows the branch in both files). Expect `BANK_BRANCH.csv: 1 row(s)`, `CE_BRANCH_INFORMATION.csv: 0 row(s)`, `ZIP: ...`.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_BRANCHES --task-name "Manage Bank Branches" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED): `Business object: Bank Branch. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Bank Branch General Information. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.
Without `BranchNumber` a US branch is refused (VERIFIED): `FND_CMN_REQ_ATTRIB_API_SERV ... You must provide a value for the Branch Number attribute`; nothing is created.

## Step 4. Read back (second export, compare, REST)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_BRANCHES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key BANK_BRANCH.csv=BankName+BankBranchName --key CE_BRANCH_INFORMATION.csv=BankName+BankBranchName \
  --expect BANK_BRANCH.csv=<BANK>+<NAME>
```
`RESULT: PASS` (VERIFIED) = in both files added 1 (`<BANK>+<NAME>`), removed 0, changed 0.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/cashBankBranches" \
  --query "q=BankBranchName='<NAME>'" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/rest_branch.json"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('count', d.get('count')); [print({k:v for k,v in i.items() if k in sys.argv[2].split(',')}) for i in d['items']]" "<RUN>/rest_branch.json" BankName,BankBranchName,BranchNumber,CountryName
```
Expect `count 1`, BANK, NAME and BRNUM.

## Rules and limits
1. Only on your own test bank; new branches only.
2. Use a made-up branch number that passes the country's check (US check digit above). VERIFIED for US: a number already used by another bank's branch is not refused (existing branches of different banks share one number), but do not copy real routing numbers.
3. Test branches stay (no CSV delete).
4. Tested on one environment, release 26D, country US.

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisite | own bank `GAPFILL_AB_C1_BK1` (US), made with manage-banks |
| Try 1 | ProcessId 100004744458240: refused, Branch Number required; nothing created |
| Try 2 | `GAPFILL_AB_C1_BR1`, branch number 123456780; ProcessId 100004744459011: 1 row processed, 0 failed |
| Export after | BANK_BRANCH 16 -> 17, CE_BRANCH_INFORMATION 16 -> 17 (your counts will be higher); RESULT: PASS; REST count 1 |
