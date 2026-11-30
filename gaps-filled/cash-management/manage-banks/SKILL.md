---
skill_id: "gosaas.gap-fills.cash-management.manage-banks"
name: "Manage Banks (GoSaaS gap fill)"
description: "Create a NEW bank (task Manage Banks) through FSCR's setup-task CSV export and import, then prove it with a second export and REST cashBanks. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 01, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_BANKS"
task_name: "Manage Banks"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new bank party. No branch or account is made. There is no delete by CSV: plan as if it stays."
---

# Manage Banks (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A bank is the top record of Cash Management's bank structure (bank > branch > bank account). It is a party with a home country. A new bank changes nothing until someone adds branches and accounts under it.
Use this skill to **add a new bank**. Never send the name of an existing bank (bank name + country is the key; it would update that bank). Read-back: a second export and REST `cashBanks` (GET; VERIFIED). REST `cashBanks` also supports POST (describe shows `create`), but this skill uses the task's own CSV route.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the new bank name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_BK1.
COUNTRY = the bank's home country, two-letter ISO code (US in the worked example).
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_BANKS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
None. A bank is stand-alone. Step 1 proves NAME is free in COUNTRY.

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANKS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['BankName', 'HomeCountry']) for r in csv.DictReader(open(d+'/CE_BANK_INFO.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME> <COUNTRY>
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml`, `CE_BANK_INFO.csv` (17 columns); a row count (it differs per environment and grows with every test bank, because test banks stay); `NAME FREE`. The export holds every bank of the environment.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key CE_BANK_INFO.csv=BankName \
  --row "CE_BANK_INFO.csv|BankName=<NAME>|HomeCountry=<COUNTRY>|Description=<NAME> test bank"
```
Only `BankName`, `HomeCountry` and `Description` are filled; `BankNumber`, dates and audit columns stay empty (VERIFIED for US: start date defaults to today, end date 4712/12/31). Other countries may require a bank number (GUESS: country-specific validation, column `ValidateCountrySpecific`). Expect `CE_BANK_INFO.csv: 1 row(s)` and `ZIP: ...`. The builder STOPs on a NAME already in the export or one that does not start with PREFIX.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_BANKS --task-name "Manage Banks" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Bank General Information. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0` and `IMPORT: PASS`.

## Step 4. Read back (second export, compare, REST)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANKS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key CE_BANK_INFO.csv=BankName+HomeCountry \
  --expect CE_BANK_INFO.csv=<NAME>+<COUNTRY>
```
`RESULT: PASS` (VERIFIED) = added 1 (`<NAME>+<COUNTRY>`), removed 0, changed 0. Banks others add between the two exports also show as "added"; the compare still prints `RESULT: PASS` as long as NAME is among the added keys and removed / changed are 0.
`rest_call.py` prints only `HTTP <status>` and the output file name (never the server address or a token); the JSON is printed only through the filter below.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/cashBanks" \
  --query "q=BankName='<NAME>'" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/rest_bank.json"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('count', d.get('count')); [print({k:v for k,v in i.items() if k in sys.argv[2].split(',')}) for i in d['items']]" "<RUN>/rest_bank.json" BankName,CountryName,BankPartyNumber
```
Expect `count 1` and NAME with its country name (VERIFIED: `United States`). Do not use `fields=CountryCode` (VERIFIED: HTTP 400, no such field).

## Rules and limits
1. New banks only. Never send an existing bank's name and country (update).
2. Test banks stay: the CSV route has no delete. REST has DELETE on `cashBanks/{BankPartyId}` (Oracle docs), but this skill never deletes.
3. A branch for this bank: skill `manage-bank-branches` (needs this bank first).
4. Tested on one environment, release 26D, country US.

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 2 files; CE_BANK_INFO.csv 17 rows (yours will be higher); NAME FREE |
| New bank | `GAPFILL_AB_C1_BK1`, US |
| Import | ProcessId 100004744458104: 1 row processed, 0 failed |
| Export after | 17 -> 18; compare RESULT: PASS; REST cashBanks count 1 |
