---
skill_id: "gosaas.gap-fills.expenses.manage-corporate-card-programs"
name: "Manage Corporate Card Programs (GoSaaS gap fill)"
description: "Create a NEW corporate card program (program, company account, upload rule) on an existing card issuer (task Manage Corporate Card Programs) through FSCR's setup-task CSV export and import. STATUS FAILED on our environment: the import cannot find the issuer site (see Rules and limits); read that before you use it. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 04, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_CORPORATE_CARD_PROGRAMS"
task_name: "Manage Corporate Card Programs"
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
  - "Read-only exports; one CSV import that would add one new card program with its company account and upload rule. No card is issued and no transaction file is loaded, so nothing is paid. There is no delete by CSV: plan as if it stays."
---

# Manage Corporate Card Programs (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

> **Status: FAILED on our test environment (2026-11-30).** Every try was refused with `FND_CMN_REQ_ATTRIB_API_SERV ... You must provide a value for the Card Issuer Site attribute`, also a round trip of a WORKING program copied unchanged under a new name. Nothing was created (export compare). The only issuer on that environment has a site name that ends in a space (GUESS: the import trims it and then cannot find the site). Steps 1 to 4 below are VERIFIED as far as the refusal; the success lines are GUESS. Next step: see Rules and limits 1.

## What it is and when to use
A corporate card program ties a card issuer (a party with usage `CREDIT_CARD_PROVIDER` and a site), a company account (payables business unit, payment terms, currency, who pays), and an upload rule (issuer file format, mapping rule, employee matching rule) together; cards and card transactions belong to a program (VERIFIED from the export; meaning GUESS). The package has 6 files; `EXM_CARD_PROGRAM` is the parent, `EXM_CC_COMPANY_ACCOUNT`, `EXM_CARD_UPLOAD_RULE` and `EXM_CARD_DOWNLOAD_PARAM` are children (columns `EXM_CARD_PROGRAM.CardProgramName/CardTypeLookupCode/CardBrandLookupCode`), and `ORA_EXM_SETUP_PARTY_REFERENCE` holds the issuer as a reference (VERIFIED from the metadata).
Use it to add a **new test program** that names an existing issuer and payables business unit only as references. Never send an existing program name, never fill `EXM_CARD_DOWNLOAD_PARAM` (it holds a user name, a password and a server for the issuer's file download: credentials an agent never enters).

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME    = the new program name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_X1
ISSUER  = an existing issuer's PartyName, and its PartyNumber ISSUERNO and site name ISSUERSITE (Step 1 lists them)
PAYBU   = a business unit with Payables and a ledger (the company account's PayablesBUName and BuName)
TERMS   = a payment terms name (e.g. Immediate)
MAPRULE = an own mapping rule (GoSaaS skill manage-card-expense-type-mapping-rules), e.g. GAPFILL_AB_X1M
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>`, `<ISSUER>`, `<ISSUERNO>`, `<ISSUERSITE>`, `<PAYBU>`, `<TERMS>`, `<MAPRULE>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_CORPORATE_CARD_PROGRAMS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An issuer (task Manage Corporate Card Issuers). The CSV cannot create one and REST `hubOrganizations` refuses the usage `CREDIT_CARD_PROVIDER` (`ZCH-105165`) (VERIFIED): a person creates a test issuer on the page (see that task's card).
2. An own mapping rule MAPRULE (GoSaaS skill `manage-card-expense-type-mapping-rules`).
3. A payables business unit PAYBU and payment terms TERMS that already exist; the program uses them only as references (GUESS: the program changes nothing on them).

## Step 1. Read-only export (files, issuers, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code EXM_MANAGE_CORPORATE_CARD_PROGRAMS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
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
d=sys.argv[1]
print('NAME TAKEN' if sys.argv[2] in [r['CardProgramName'] for r in csv.DictReader(open(d+'/EXM_CARD_PROGRAM.csv',encoding='utf-8-sig'))] else 'NAME FREE')
for r in csv.DictReader(open(d+'/ORA_EXM_SETUP_PARTY_REFERENCE.csv',encoding='utf-8-sig')):
    print('issuer number', r['PartyNumber'], '| site name ends with a space:', r['PartySiteName']!=r['PartySiteName'].rstrip())
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 7 files (metadata + 6 CSVs: `EXM_CARD_DOWNLOAD_PARAM`, `EXM_CARD_PROGRAM`, `EXM_CARD_UPLOAD_RULE`, `EXM_CC_COMPANY_ACCOUNT`, `EXM_CORPORATE_CARD_ISSUER`, `ORA_EXM_SETUP_PARTY_REFERENCE`); `NAME FREE`; one line per issuer. Use an issuer whose site name does **not** end with a space (our only issuer's did: GUESS that this is the cause of the failure). Build the package from THIS task's export: a package from the issuer task's export gives HTTP 400 and no ProcessId (VERIFIED).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
P="EXM_CARD_PROGRAM.CardProgramName=<NAME>|EXM_CARD_PROGRAM.CardTypeLookupCode=TRAVEL|EXM_CARD_PROGRAM.CardBrandLookupCode=Visa"
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key EXM_CARD_PROGRAM.csv=CardProgramName \
  --copy-row "ORA_EXM_SETUP_PARTY_REFERENCE.csv|PartyNumber=<ISSUERNO>" \
  --row "EXM_CARD_PROGRAM.csv|CardProgramName=<NAME>|CardTypeLookupCode=TRAVEL|CardBrandLookupCode=Visa|Description=<NAME> test card program, no cards|EnableCcTokenFlag=Y" \
  --row "EXM_CC_COMPANY_ACCOUNT.csv|$P|CompanyAccountName=<NAME>_ACCT|PaymentTermName=<TERMS>|PayablesBUName=<PAYBU>|CardIssuerName=<ISSUER>|CardIssuerSiteName=<ISSUERSITE>|CardIssuerNumber=<ISSUERNO>|PartyNumber=<ISSUERNO>|InclPersonalExpenseFlag=N|OverlayBalancingSegFlag=N|PaymentCurrencyCode=USD|PaymentDueFromCode=BOTH|BuName=<PAYBU>|Country=US|MultiCurrencyEnabled=N" \
  --row "EXM_CARD_UPLOAD_RULE.csv|$P|FileFormatCode=FILE_FMT_MSTRCARD_CDF3|CcExpTypSumSourceCol=SIC_CODE|MapTypeCode=<MAPRULE>|MapTypeCode1=<MAPRULE>"
```
- The issuer's reference row is copied **unchanged** from the export (`--copy-row`): without it the import says `You must provide a value for the Card Issuer attribute` (VERIFIED, try 2). With it, the issuer is found and the import asks for the issuer site (VERIFIED, try 3).
- Values for type, brand, file format and source column are those of programs made on the page (VERIFIED from the export).

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code EXM_MANAGE_CORPORATE_CARD_PROGRAMS --task-name "Manage Corporate Card Programs"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Our result (VERIFIED, every try): `Business object: Corporate Card Transaction Download Parameter. Status: Completed with errors`, `A total of 1 rows were processed. 1 rows of them failed`, `Message Code: FND_CMN_REQ_ATTRIB_API_SERV. Message Text: You must provide a value for the Card Issuer Site attribute`, all 5 objects `Completed with errors`, `IMPORT: FAIL`. Expected on success (GUESS): every object `Completed successfully`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step always: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code EXM_MANAGE_CORPORATE_CARD_PROGRAMS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key EXM_CARD_PROGRAM.csv=CardProgramName --key EXM_CC_COMPANY_ACCOUNT.csv=CompanyAccountName \
  --key EXM_CARD_UPLOAD_RULE.csv=EXM_CARD_PROGRAM.CardProgramName --key EXM_CORPORATE_CARD_ISSUER.csv=PartyNumber \
  --key ORA_EXM_SETUP_PARTY_REFERENCE.csv=PartyNumber --key EXM_CARD_DOWNLOAD_PARAM.csv=EXM_CARD_PROGRAM.CardProgramName
```
On a refusal (VERIFIED): every file added 0, removed 0, changed 0 (the copied issuer row is not changed). On success (GUESS): program, company account and upload rule each added 1 (NAME), issuer files changed 0.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Corporate Card Programs**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. **Next step to make this work:** a person creates ONE test issuer on the page (task Manage Corporate Card Issuers, name with PREFIX, a site name without a trailing space), then run this skill with that issuer. If it still asks for the site, compare the issuer row of that export column by column with this skill's company account row.
2. New programs only; never send an existing program name; never fill `EXM_CARD_DOWNLOAD_PARAM` (credentials).
3. The issuer task exports the same 6 files: run imports of the two tasks one after the other.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED refusals, 2026-11-30)
| Try | What changed | Result |
|---|---|---|
| 1 | package built from the ISSUER task's export | HTTP 400 before a ProcessId; nothing created |
| 2 | own export, no issuer reference row | ProcessId 100004743494834: `Card Issuer attribute` required |
| 3 | + issuer reference row copied unchanged, issuer number | ProcessId 100004743492710: `Card Issuer Site attribute` required |
| 4 (round trip) | a working program's 4 rows copied unchanged under `GAPFILL_AB_E4_CP2` | ProcessId 100004743494903: same `Card Issuer Site` refusal |
| Export after | | every file added 0, removed 0, changed 0 |
