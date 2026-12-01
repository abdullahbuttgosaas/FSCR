---
skill_id: "gosaas.gap-fills.cash-management.manage-payment-instruments"
name: "Manage Payment Instruments (GoSaaS gap fill)"
description: "Create a NEW first-party payment instrument on your own test legal entity and bank, with no Payables use (task Manage Payment Instruments), through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 03, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_CE_MANAGE_PAYMENT_INSTRUMENTS"
task_name: "Manage Payment Instruments"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new payment instrument with Payables use off and no business unit use. No delete by CSV."
---

# Manage Payment Instruments (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
A payment instrument is a first-party instrument of your company at a bank (for example a bank-issued card account used for virtual card payments): network, instrument type, currency, owning legal entity and bank, with optional limits, billing cycle, GL accounts and business unit uses (Oracle table CE_PAYMENT_INSTRUMENTS; NOT NULL there: network, type, currency, legal entity, ledger currency, start date).
Use this skill to **add one new instrument with Payables use off, no pooling and no business unit use**, owned by your own test legal entity at your own test bank. Never send an existing alias (key: update). No REST resource (VERIFIED in the read-only assessment of 30 Nov 2026: `cashPaymentInstruments`, `paymentInstruments`, `paymentCards` HTTP 404); the second export is the read-back.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the instrument alias: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_PI1.
LE   = the NAME of a legal entity you own (skill common-features/test-legal-entity).
BANK = the name of a bank you own (skill cash-management/manage-banks) and COUNTRY its home country code (e.g. US).
CUR  = the instrument currency and the ledger currency, e.g. USD.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_CE_MANAGE_PAYMENT_INSTRUMENTS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. LE exists and is yours: `python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/legalEntitiesLOV --query onlyData=true --query "q=Name='<LE>'" --no-open-browser --output "<RUN>/le.json"` then `python -I -c "import json,sys;print('count',json.load(open(sys.argv[1]))['count'])" "<RUN>/le.json"` must print `count 1` (else make it with `<GAPS>/common-features/test-legal-entity/SKILL.md`). `rest_call.py` prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line (never the server address or a token); read the JSON only through the filter shown.
2. BANK exists and is yours: `python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/cashBanks --query onlyData=true --query "q=BankName='<BANK>'" --no-open-browser --output "<RUN>/bank.json"` then the same count line on `<RUN>/bank.json` must print `count 1` (else make it with `<GAPS>/cash-management/manage-banks/SKILL.md`).

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_CE_MANAGE_PAYMENT_INSTRUMENTS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['PaymentInstrumentAlias']) for r in csv.DictReader(open(d+'/ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 3 files: `ASM_SETUP_CSV_METADATA.xml`, `ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv` (52 columns), `ORA_CE_PAYMENT_INSTRUMENT_USE.csv` (34 columns); row counts (the count differs per environment and grows with every test record, because test records stay) (0 on our environment before the first test); `NAME FREE`.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv=PaymentInstrumentAlias \
  --row "ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv|PaymentInstrumentAlias=<NAME>|PaymentNetworkCode=VISA|InstrumentTypeCode=CARD|CurrencyCode=<CUR>|MultiCurrencyAllowedFlag=N|LedgerCurrencyCode=<CUR>|StartDate=2026/01/01|ApUseAllowedFlag=N|PoolingEnabledFlag=N|LegalEntityName=<LE>|LegalEntityNameT=<LE>|BankName=<BANK>|BankNameT=<BANK>|BankHomeCountry=<COUNTRY>"
```
- `PaymentNetworkCode=VISA` and `InstrumentTypeCode=CARD` were accepted and stored as sent (VERIFIED). Their lookups (`ORA_CE_PAYMENT_NETWORK_TYPE`, `ORA_CE_PAYMENT_INSTRUMENT_TYPE`, names from Oracle's table docs) cannot be read by REST (`standardLookups`, `commonLookups`, `fndStaticLookups` all return 0 rows; VERIFIED), so whether these are the codes the page offers is a **GUESS**. Use them only for a test instrument.
- No ledger name, GL segments, limits, payment term, billing cycle or use row: all optional in Oracle's table (VERIFIED accepted without them). `StartDate` in yyyy/mm/dd.
Expect `ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv: 1 row(s)`, `ORA_CE_PAYMENT_INSTRUMENT_USE.csv: 0 row(s)`, `ZIP: <path>`.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_CE_MANAGE_PAYMENT_INSTRUMENTS --task-name "Manage Payment Instruments" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: `Business object: Payment Instrument. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Payment Instrument Use. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_CE_MANAGE_PAYMENT_INSTRUMENTS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv=PaymentInstrumentAlias --key ORA_CE_PAYMENT_INSTRUMENT_USE.csv=ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.PaymentInstrumentAlias \
  --expect ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv=<NAME>
```
`RESULT: PASS` (VERIFIED) = instrument file added 1 (NAME), use file 0 / 0 / 0, nothing removed or changed. Your row (safe columns only):
```bash
python -I -c "import csv,sys; [print({k:v for k,v in r.items() if v and k not in ('CreatedBy','LastUpdatedBy','LastUpdateLogin')}) for r in csv.DictReader(open(sys.argv[1]+'/ORA_CE_PAYMENT_INSTRUMENT_INFORMATION.csv',encoding='utf-8-sig')) if r['PaymentInstrumentAlias']==sys.argv[2]]" "<RUN>/export_after/unz" <NAME>
```
Expect your network, type, currency, LE and BANK (VERIFIED).

## Rules and limits
1. New instruments only, on your own legal entity and bank; Payables use off, no pooling, no business unit use, so no payment process can pick it (GUESS that AP use off is enough; no use row was sent, VERIFIED).
2. Never send a real card number (`NetworkInstrumentIdentifier` stays empty).
3. Test instruments stay (no CSV delete).
4. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | own legal entity `GAPFILL_AB_B14_LE1`, own bank `GAPFILL_AB_C1_BK1` (US) |
| Export before | 3 files; 0 and 0 rows; NAME FREE |
| New instrument | `GAPFILL_AB_C3_PI1`, VISA / CARD, USD |
| Import | ProcessId 100004743512663: 1 row processed, 0 failed; 2 objects succeeded |
| Export after | instruments 0 -> 1; RESULT: PASS |
