---
skill_id: "gosaas.gap-fills.receivables.brazil-bank-update-codes"
name: "Manage Bank Collection Document Update Codes for Brazil: add a bank occurrence code by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new bank occurrence (collection document update) code for a Brazilian bank through FSCR's task-level FSM CSV export and import, and proves it with a second export. Includes how to make an own test Brazilian bank by REST first. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 16, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables, Brazil)"
task_code: "ORA_JL_MANAGE_BANK_COLLECTION_DOCUMENT_UPDATE_CODES_FOR_BRAZIL"
task_name: "Manage Bank Collection Document Update Codes for Brazil"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts (rest_call.py, read_import_log.py)"
  - "a Brazilian bank of your own (Step 0)"
side_effects:
  - "One import that adds one occurrence code to your own Brazilian bank. Step 0 (only if you have no Brazilian bank) adds one bank party by REST. No delete: plan as if both stay."
---

# Manage Bank Collection Document Update Codes for Brazil (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is
Brazilian banks send back "occurrences" (updates) on collection documents: remittance accepted, paid, protested and so on. This task maps each bank's own occurrence code to an occurrence type and a standard occurrence. Rows belong to a bank (`BankNumber`, `PartyNumber`, `BankName`, `HomeCountry` BR).
Export (VERIFIED): one file `ORA_JL_AR_BANK_ADJUSTMENT_CODE.csv` (40 columns: `BankOccurrenceCode`, `BankOccurrenceType`, `StdOccurrenceCode`, `Description`, `Enable`, `DaysToSend`, `RemittanceMedia`, `BankNumber`, `PartyNumber`, `BankName`, `HomeCountry`, `NewRecord`, 30 DFF `Attribute*` columns, audit columns), service `CollDocUpdateService`.

## Placeholders
```text
FSCR   = the FSCR root folder (read only)
GAPS   = the gaps-filled folder;  R = <GAPS>/receivables/scripts;  H = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path); mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
BANK   = your own Brazilian bank name (starts with PREFIX); BNUM = its bank number; PNUM = its party number
CODE   = a new occurrence code for BANK, 2 digits (VERIFIED: 91), not yet used for BANK
```
Write paths out in every block (shell variables do not carry over). Replace every `<...>` (they are not shell variables); keep the quotes, the gaps-filled path has a space.

## Shell and safety (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`; paths as `E:/...`; FSCR scripts with `python -B`, one-liners with `python -I`.
- Never print tokens, the server address or user names. Never print an export CSV whole or the metadata XML or the import log (they hold user names and the environment name); FSCR's export file names start with the environment name: do not copy them into reports.
- Sign-in: on HTTP 401/403 or a hang, run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person may need to finish the browser page).
- Never import twice after a dropped connection: run Step 4 first. A connection timeout (for example WinError 10060) is not a sign-in problem.

## Step 0. Your own Brazilian bank (skip if you have one)
Check: `cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/cashBanks --query "q=BankName='<BANK>'" --query onlyData=true --query "fields=BankPartyNumber,BankName,BankNumber,CountryName" --output bank.json > bank.log 2>&1; python -I -c "import json; print(json.load(open('bank.json'))['items'])"`
- One row with `CountryName` Brazil: take `BankNumber` (BNUM) and `BankPartyNumber` (PNUM).
- None: write `<RUN>/bankbody.json` = `{"BankName":"<BANK>","CountryName":"Brazil","BankNumber":"<BNUM>","Description":"<BANK> test bank"}` and POST it once to the same resource with `--method POST --body-file bankbody.json --output bankpost.json`. VERIFIED: HTTP 201 with `BankPartyNumber`. Approval for this POST is part of the approval below.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_JL_MANAGE_BANK_COLLECTION_DOCUMENT_UPDATE_CODES_FOR_BRAZIL --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "
import zipfile,glob,csv,io,sys
z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder')
r=list(csv.DictReader(io.StringIO(zipfile.ZipFile(z[0]).read('ORA_JL_AR_BANK_ADJUSTMENT_CODE.csv').decode('utf-8-sig'))))
print('rows', len(r)); print('CODE TAKEN' if any(x['BankNumber']==sys.argv[2] and x['BankOccurrenceCode']==sys.argv[3] for x in r) else 'CODE FREE')
" "<RUN>/exp1" <BNUM> <CODE>
```
Expect `ZIP written`, a row count (all occurrence codes of all banks, not only yours; it can be above 0) and `CODE FREE`.

## Step 2. Build (offline)
Write `<RUN>/rows.json` (VERIFIED values):
```json
{"ORA_JL_AR_BANK_ADJUSTMENT_CODE.csv":[{"BankOccurrenceCode":"<CODE>","BankOccurrenceType":"REMITTANCE","StdOccurrenceCode":"REMITTANCE","BankNumber":"<BNUM>","PartyNumber":"<PNUM>","BankName":"<BANK>","HomeCountry":"BR","Description":"<PREFIX>test code <CODE>","Enable":"Y","DaysToSend":"5","RemittanceMedia":"Electronic"}]}
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<R>/build_fsm_package.py" --export "$(ls "<RUN>"/exp1/*.zip)" --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/new.zip"
```
Expect `wrote new.zip {'ORA_JL_AR_BANK_ADJUSTMENT_CODE.csv': 1}`. `Description`: any text starting with PREFIX. Other occurrence types and standard codes: GUESS (only REMITTANCE / REMITTANCE was loaded).

## Step 3. Import
Approval: the person must approve the environment, BANK and CODE (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_JL_MANAGE_BANK_COLLECTION_DOCUMENT_UPDATE_CODES_FOR_BRAZIL --task-name "Manage Bank Collection Document Update Codes for Brazil" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result" | tail -8
```
Success (VERIFIED): `Brazilian Receivables Bank Update. Status: Completed successfully`, `1 rows were processed. 0 rows of them failed`, `IMPORT: PASS`. Report the ProcessId from the grep line.
If `import.out` ends without a completed status, or `read_import_log.py` says `found 0 process logs`, the import may still have run on the server (VERIFIED in the fresh test: the status poll timed out, the row was created). Do not import again: run Step 4; its compare decides pass or fail (`added 1` = done; `added 0` a few minutes later = nothing was made).

## Step 4. Read back (second export and compare)
Run Step 1's export again with `exp1` replaced by `exp2` (only the export command), then:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<R>/compare_fsm_exports.py" "$(ls "<RUN>"/exp1/*.zip)" "$(ls "<RUN>"/exp2/*.zip)" --prefix <PREFIX>
```
Pass (VERIFIED): `added 1, removed or changed 0`, the added row shows your CODE, BNUM, BANK and `NewRecord N`, and `RESULT: only prefix rows added, nothing removed or changed`. (Codes others add between the two exports also show as added.)

## Rules and limits
1. Only on your own bank; never add codes to a real bank (that changes how its returns are read).
2. Key = bank + code (GUESS); a used code would update that row: Step 1 checks it.
3. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes only). Do not reuse these names.
| Step | Result |
|---|---|
| Step 0 | no Brazilian bank existed; `GAPFILL_AB_AR16_BRBK1`, Brazil, bank number 987: HTTP 201, party 133381 |
| Export | 0 rows, CODE FREE |
| Import | code 91, ProcessId 100004744565438: 1 row, 0 failed, IMPORT: PASS |
| Read back | added 1 (91, 987, REMITTANCE), removed or changed 0: PASS |
| Fresh test F | code 95, ProcessId 100004744565482: status poll timed out (no log); Step 4 compare added 1, removed or changed 0: PASS |
