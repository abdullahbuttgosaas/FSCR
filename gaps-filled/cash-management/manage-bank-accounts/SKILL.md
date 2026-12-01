---
skill_id: "gosaas.gap-fills.cash-management.manage-bank-accounts"
name: "Manage Bank Accounts (GoSaaS gap fill)"
description: "Create a NEW internal bank account with no business unit uses on your own test legal entity, bank and branch (task Manage Bank Accounts), through FSCR's setup-task CSV export and import. Failed on the first environment: owner legal entity not accepted (data access). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 03, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_BANK_ACCOUNTS"
task_name: "Manage Bank Accounts"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that would add one new bank account with no uses. Never created on the test environment (refused)."
---

# Manage Bank Accounts (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

> **Status: failed on our environment (2026-12-01).** Oracle would not accept our own test legal entity as the account owner (`AccountOwnerOrgId` / `AccountOwnerPartyId`), by REST or by CSV. The signed-in test user also cannot see any bank account, so a read-back is not possible. See "Why it failed" before you use this skill.

## What it is and when to use
An internal bank account belongs to a legal entity (the account owner) at a bank branch. It can be used for Payables, Receivables and payroll, and it holds GL accounts, reconciliation rule sets, payment documents and access grants. Many processes pick accounts by business unit use.
Use this skill to **add one new account with no business unit uses**, owned by your own test legal entity at your own test bank and branch. Never send an existing account name (key: update).

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME   = the new account name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_BA1.
NUMBER = a made-up account number (digits only), e.g. 900000000031.
LE     = the NAME of a legal entity you own (skill common-features/test-legal-entity).
BANK, BRANCH = a bank and branch you own (skills cash-management/manage-banks, manage-bank-branches); COUNTRY = the bank's country code.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_BANK_ACCOUNTS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. LE, BANK and BRANCH exist and are yours (REST `legalEntitiesLOV` q=Name, `cashBanks` q=BankName, `cashBankBranches` q=BankBranchName each `count 1`). `rest_call.py` prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line (never the server address or a token); read the JSON only through the filter shown.
2. **The signed-in user must have Cash Manager data access to LE** (GUESS from the failure below: the owner check failed for an LE with no data access grant; other legal entities hold Cash Manager grants). Check (read only, prints counts and role names only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/dataSecurities --query onlyData=true --query "q=SecurityContextValue='<LE>'" --query limit=50 --no-open-browser --output "<RUN>/ds_le.json"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('grants on LE:', d['count'], sorted({i.get('RoleNameCr') for i in d['items']}))" "<RUN>/ds_le.json"
```
   `grants on LE: 0`: stop. A person must decide on a grant (granting a real user data access is outside a test skill).
3. The user should see bank accounts: `cashBankAccounts` GET with `limit=1` must show `count` above 0 when accounts exist (VERIFIED on our environment: 0, while `cashBankAccountsLOV` lists 20 accounts). With 0, no read-back is possible.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_ACCOUNTS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['BankAccountName']) for r in csv.DictReader(open(d+'/CE_BANK_ACCOUNT_INFORMATION.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 9 files: `ASM_SETUP_CSV_METADATA.xml` and 8 CSVs: `CE_BANK_ACCOUNT_INFORMATION.csv` (139 columns), `CE_BANK_ACCOUNT_USE.csv`, `CE_BANK_ACCOUNT_GL_ACCOUNT.csv`, `CE_BANK_ACCOUNT_CHECKBOOK.csv`, `ORA_CE_BANK_ACCOUNT_CHKBOOK.csv`, `CE_BANK_ACCOUNT_TRX_CREAT_RULE.csv`, `ORA_CE_BANK_ACCOUNT_GRANT.csv`, `ORA_CE_BANK_ACCOUNT_PAY_DOC_CAT.csv`. On our environment **all had 0 rows** although accounts exist: the export is filtered by the same bank account security, so it cannot prove an account is free or new.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key CE_BANK_ACCOUNT_INFORMATION.csv=BankAccountName \
  --row "CE_BANK_ACCOUNT_INFORMATION.csv|BankAccountName=<NAME>|BankAccountNum=<NUMBER>|CurrencyCode=USD|Description=<NAME> test account, no uses|BankName=<BANK>|BankBranchName=<BRANCH>|BankBranchNameT=<BRANCH>|BankHomeCountry=<COUNTRY>|HomeCountry=<COUNTRY>|CountryCodeT=<COUNTRY>|Name=<LE>|LegalEntityNameT=<LE>|AccountClassification=INTERNAL|ApUseAllowedFlag=N|ArUseAllowedFlag=N|PayUseAllowedFlag=N|XtrUseAllowedFlag=N|MultiCurrencyAllowedFlag=N|NettingAcctFlag=N|PooledFlag=N|ZeroAmountAllowed=N|DataSecurityFlag=N"
```
- VERIFIED (JBO-27014 on our tries): `AccountClassification` and `BankBranchNameT` are required; with them sent, only `AccountOwnerOrgId` and `AccountOwnerPartyId` (the owner legal entity) were still missing.
- GUESS: which column Oracle resolves into the owner. `Name` and `LegalEntityNameT` with the LE name were not resolved on our environment.
- No use, GL account, checkbook, grant or payment document rows: an account with no business unit use is not offered to any process (GUESS).

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_ACCOUNTS --task-name "Manage Bank Accounts" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success would read `Business object: Bank Account. Status: Completed successfully` and `IMPORT: PASS` (GUESS: never seen). Seen on our environment (VERIFIED): `Status: Completed with errors`, `JBO-27014: Attribute AccountOwnerOrgId in BankAccountEO__DefCustomizer__ is required` (and `AccountOwnerPartyId`); all 8 objects failed; nothing created.

**REST alternative** (VERIFIED refused the same way): `POST /fscmRestApi/resources/11.13.18.05/cashBankAccounts` with `BankAccountName`, `BankAccountNumber`, `CurrencyCode`, `LegalEntityName`, `BankName`, `BankBranchName`, `CountryName` and the use flags false (mandatory in `describe`: name, number, currency, legal entity) answered `HTTP 400: The value of the attribute AccountOwnerOrgId isn't valid.`

## Step 4. Read back
REST `cashBankAccounts` q=`BankAccountName='<NAME>'` (needs Prerequisite 3) and a second export compared with the first (`compare_exports.py --key CE_BANK_ACCOUNT_INFORMATION.csv=BankAccountName --expect CE_BANK_ACCOUNT_INFORMATION.csv=<NAME>`). `cashBankAccountsLOV` (fields BankAccountId, BankAccountName, MaskedAccountNumber) lists accounts even when `cashBankAccounts` shows none (VERIFIED), so it is the fallback proof that NAME exists or not.

## Why it failed (2026-12-01)
1. Owner refused by both routes for our own legal entity `GAPFILL_AB_B14_LE1`, which exists (`legalEntitiesLOV` count 1) and works as owner of a payment instrument (task Manage Payment Instruments, same day).
2. `dataSecurities` shows 0 grants on that legal entity; other legal entities hold Cash Manager grants. The test user also sees 0 bank accounts in `cashBankAccounts` and in the export, while 20 exist (`cashBankAccountsLOV`).
3. Next step: a person (AB) decides whether the test user may get a Cash Manager data access grant on the test legal entity (REST `dataSecurities` POST, rule: the user must already hold the role). Then re-run Step 3 once and read back by REST.

## Rules and limits
1. New accounts only, on your own legal entity, bank and branch, with no business unit use; never change an existing account.
2. Never use a real account number.
3. No CSV delete.
4. Tried on one environment, release 26D: failed (see above).

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Try | Route | Result |
|---|---|---|
| 1 | REST POST | network error before connecting; nothing created (LOV checked over 10 minutes) |
| 2 | REST POST `GAPFILL_AB_C3_BA1` | HTTP 400 AccountOwnerOrgId isn't valid |
| 3 | CSV, ProcessId 100004743506456 | JBO-27014 AccountOwnerOrgId, AccountOwnerPartyId, AccountClassification, BankBranchNameT required |
| 4 | CSV, ProcessId 100004743506599 | JBO-27014 AccountOwnerOrgId, AccountOwnerPartyId still required |
