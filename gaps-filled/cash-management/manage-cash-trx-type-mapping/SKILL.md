---
skill_id: "gosaas.gap-fills.cash-management.manage-cash-trx-type-mapping"
name: "Manage Cash Transaction Type Mapping (GoSaaS gap fill)"
description: "Map a NEW, own payment method to a bank statement transaction type (task Manage Cash Transaction Type Mapping) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 03, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_CASH_TRANSACTION_TYPE_MAPPING"
task_name: "Manage Cash Transaction Type Mapping"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one own payment method (Cash Management use only) and one import that adds its mapping. No existing method is touched. No delete by CSV."
---

# Manage Cash Transaction Type Mapping (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
A cash transaction type mapping tells reconciliation which bank statement transaction type (for example CHK, EFT, MSC) a Payables payment method or a Receivables receipt method stands for. The key is the method code plus the mapping type (`DISBURSEMENT` or `RECEIPT`).
Use this skill to **map a NEW payment method that you created yourself**. Never send a row for an existing method (the same key would update it and change how its payments reconcile for everyone). There is no REST resource (VERIFIED in the read-only assessment of 30 Nov 2026: `cashTransactionTypeMappings`, `cashTransactionTypeMapping` HTTP 404); the second export is the read-back.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
METHOD = the new payment method code (and its name): PREFIX + short name (upper case, digits, _), at most 30 characters, e.g. GAPFILL_AB_PM1. Made in the prerequisite.
TTYPE  = the statement transaction type for it, e.g. MSC (types seen in the export: ACH, CHK, EFT, MSC, BKF).
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_CASH_TRANSACTION_TYPE_MAPPING --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. **Your own payment method METHOD** (task Manage Payment Methods, `IBY_MANAGE_PAYMENT_METHODS`), made with Cash Management use only (Payables and Receivables use off, no usage rules), so no payment can pick it. Read-only export into `<RUN>/pm_before` (same export command as Step 1 with `--task-code IBY_MANAGE_PAYMENT_METHODS`, `--output-dir "<RUN>/pm_before"` and its output saved to `"<RUN>/pm_before.out"`; the unzip line writes `<RUN>/pm_before/unz`), then check METHOD is free:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; k={r['PaymentMethodCode'] for r in csv.DictReader(open(sys.argv[1]+'/ORA_IBY_FD_PARENT_PAY_MET.csv',encoding='utf-8-sig'))}; print('METHOD TAKEN: pick another' if sys.argv[2] in k else 'METHOD FREE')" "<RUN>/pm_before/unz" <METHOD>
```
   If `METHOD TAKEN` and it is yours (made earlier by this skill), skip to Step 1. Otherwise build and import (all usage flags `O` = optional, as on user-made methods; VERIFIED):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
FL="PaymentFormatAplFlag=O|BankChargeBearerAplFlag=O|PaymentReasonAplFlag=O|PaymentReasonComntAplFlag=O|RemittanceMessage1AplFlag=O|RemittanceMessage2AplFlag=O|RemittanceMessage3AplFlag=O|UniqueRemittanceIdAplFlag=O|UriCheckDigitAplFlag=O|DeliveryChannelAplFlag=O|SettlementPriorityAplFlag=O|ExclusivePmtAplFlag=O|ExternalBankAcctAplFlag=O|SupportBillsPayableFlag=N"
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/pm_before/unz" --out "<RUN>/pm_payload/new.zip" --prefix <PREFIX> \
  --key ORA_IBY_FD_PARENT_PAY_MET.csv=PaymentMethodCode \
  --row "ORA_IBY_FD_PARENT_PAY_MET.csv|PaymentMethodCode=<METHOD>|$FL|PaymentMethodName=<METHOD>|Description=<METHOD> test method, cash management only|SeededFlag=N|StartDate=2026/01/01|EndDate=4712/12/31|PmtEnableAp=N|PmtEnableAr=N|PmtEnableCe=Y" \
  --row "ORA_IBY_FD_PARENT_PAY_MET_TRANSLATION.csv|ORA_IBY_FD_PARENT_PAY_MET.PaymentMethodCode=<METHOD>|PaymentMethodCode=<METHOD>|Language=US|SourceLang=US|PaymentMethodName=<METHOD>|Description=<METHOD> test method, cash management only"
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code IBY_MANAGE_PAYMENT_METHODS --task-name "Manage Payment Methods" \
  --zip-file "<RUN>/pm_payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/pm_import" > "<RUN>/pm_import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/pm_import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/pm_import"
```
   `StartDate` must be a date in the past, written yyyy/mm/dd. `EndDate` is required: without it the row is refused with `FND_CMN_TO_ERLY_EQ_FRM_DATE` (VERIFIED, nothing created). Success (VERIFIED): `Disbursement Payment Method Usage ... Completed successfully`, `Disbursement Payment Method ... Completed successfully`, `Total Objects Succeeded: 2`, `IMPORT: PASS`.
   **No ProcessId line** (`read_import_log.py` says `found 0 process logs`; seen once on a network drop, `Remote end closed connection without response`, VERIFIED): never import the same METHOD again. To see the error safely, print only the last lines of the output with addresses masked: `python -I -c "import re,sys; [print(re.sub(r'https?://\\S+','<url>',l.rstrip())) for l in open(sys.argv[1],encoding='utf-8',errors='replace').readlines()[-5:]]" "<RUN>/pm_import.out"`. Wait about 10 minutes, run the second export below and check METHOD; if it is still not there, a new try needs the person's approval and a NEW METHOD name (if the first import still lands later, it is then a separate record, not a second load of the same one).
   Then prove it with a second export into `<RUN>/pm_after` (same export command as Step 1 with `--task-code IBY_MANAGE_PAYMENT_METHODS`; its unzip line writes `<RUN>/pm_after/unz`; the before export is unzipped to `<RUN>/pm_before/unz` the same way) and:
```bash
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/pm_before/unz" "<RUN>/pm_after/unz" \
  --key ORA_IBY_FD_PARENT_PAY_MET.csv=PaymentMethodCode --key ORA_IBY_FD_PARENT_PAY_MET_TRANSLATION.csv=PaymentMethodCode+Language \
  --expect ORA_IBY_FD_PARENT_PAY_MET.csv=<METHOD> --expect ORA_IBY_FD_PARENT_PAY_MET_TRANSLATION.csv=<METHOD>+US
```
   `RESULT: PASS` = method and translation added 1 each, every other file 0 / 0 / 0 (VERIFIED).

## Step 1. Read-only export (files, row counts, METHOD not mapped yet)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_TRANSACTION_TYPE_MAPPING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['PmtRctMthdKey', 'MappingType']) for r in csv.DictReader(open(d+'/CE_CASH_TRANSACTION_TYPE.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <METHOD> DISBURSEMENT
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml`, `CE_CASH_TRANSACTION_TYPE.csv` (12 columns); a row count (the count differs per environment and grows with every test record, because test records stay) (most rows are seeded, `SeededFlag=Y`); `NAME FREE` (METHOD has no DISBURSEMENT mapping yet).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key CE_CASH_TRANSACTION_TYPE.csv=PmtRctMthdKey \
  --row "CE_CASH_TRANSACTION_TYPE.csv|PmtRctMthdKey=<METHOD>|ActiveFlag=Y|TrxType=<TTYPE>|MappingType=DISBURSEMENT|SeededFlag=N"
```
`PaymentTypeName`, `LegislationCode` and audit columns stay empty (VERIFIED). Expect `CE_CASH_TRANSACTION_TYPE.csv: 1 row(s)` and `ZIP: <path>`.

## Step 3. Import
Approval: the person must approve the environment, the task and METHOD before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_TRANSACTION_TYPE_MAPPING --task-name "Manage Cash Transaction Type Mapping" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: `Business object: Cash Transaction Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_TRANSACTION_TYPE_MAPPING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key CE_CASH_TRANSACTION_TYPE.csv=PmtRctMthdKey+MappingType \
  --expect CE_CASH_TRANSACTION_TYPE.csv=<METHOD>+DISBURSEMENT
```
`RESULT: PASS` (VERIFIED) = added 1 (`<METHOD>+DISBURSEMENT`), removed 0, changed 0.

## Rules and limits
1. Map only a payment method you made yourself; never re-map an existing method.
2. The test method has Payables and Receivables use off and no usage rules, so no payment uses it (GUESS that this keeps it out of every payment process request; it is not in any usage list, VERIFIED by the compare).
3. Receipt methods (`MappingType=RECEIPT`) were not tested (GUESS: same row with an own receipt method).
4. Test methods and mappings stay (no CSV delete).
5. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisite | own method `GAPFILL_AB_C3_PM1`: try 1 ProcessId 100004743512496 refused (no EndDate, nothing created); try 2 ProcessId 100004744460983 PASS; methods 44 -> 45 |
| Export before | 2 files; 25 rows; NAME FREE |
| New mapping | `GAPFILL_AB_C3_PM1`, DISBURSEMENT, type MSC |
| Import | ProcessId 100004743512507: 1 row processed, 0 failed |
| Note | ProcessIds are not in time order (two number ranges); that is normal |
| Export after | 25 -> 26 (your counts will be higher); RESULT: PASS |
