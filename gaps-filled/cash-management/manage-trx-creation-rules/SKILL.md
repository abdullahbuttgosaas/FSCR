---
skill_id: "gosaas.gap-fills.cash-management.manage-trx-creation-rules"
name: "Manage Bank Statement Transaction Creation Rules (GoSaaS gap fill)"
description: "Create a NEW bank statement transaction creation rule on no bank account (task Manage Bank Statement Transaction Creation Rules) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 03, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_BANK_STATEMENT_TRANSACTION_CREATION_RULES"
task_name: "Manage Bank Statement Transaction Creation Rules"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new rule. The rule is on no bank account, so it creates no transactions. No delete by CSV."
---

# Manage Bank Statement Transaction Creation Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
A bank statement transaction creation rule tells Cash Management to create an external cash transaction (for example a bank fee) from a statement line that matches a transaction code and, optionally, a search text. A rule does nothing until it is assigned to a bank account (the assignment is part of the bank account, not of this task).
Use this skill to **add a new rule that is on no bank account**. Never send an existing rule name (key: update) and never assign the test rule to a bank account. There is no REST resource for the rule itself (VERIFIED in the read-only assessment of 30 Nov 2026: `cashBankStatementTransactionCreationRules` HTTP 404; the REST child `cashBankAccounts/.../bankAccountTransactionCreationRules` only assigns a rule to an account). The second export is the read-back.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME  = the new rule name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_TR1.
LE    = the legal entity IDENTIFIER of a legal entity you own (a PREFIX test legal entity; skill common-features/test-legal-entity makes one, its identifier = its name).
TCODE = a bank statement transaction code you own (skill cash-management/manage-bank-statement-transaction-codes), and TTYPE its transaction type (e.g. MSC).
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CREATION_RULES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. LE exists and is yours. Check (read only): `python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/legalEntitiesLOV --query onlyData=true --query "q=LegalEntityIdentifier='<LE>'" --no-open-browser --output "<RUN>/le.json"`, then `python -I -c "import json,sys;print('count',json.load(open(sys.argv[1]))['count'])" "<RUN>/le.json"` must print `count 1`. If 0: make one with `<GAPS>/common-features/test-legal-entity/SKILL.md` first. `rest_call.py` prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line (never the server address or a token); read the JSON only through the filter shown.
2. TCODE exists and is yours: Step 1 of `<GAPS>/cash-management/manage-bank-statement-transaction-codes/SKILL.md` prints `NAME TAKEN` for it (that is the proof); make one with that skill if you have none. Use its type as TTYPE.

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CREATION_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['RuleName']) for r in csv.DictReader(open(d+'/CE_CASHFLOW_MAPPING_RULE.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml`, `CE_CASHFLOW_MAPPING_RULE.csv` (20 columns); a row count (the count differs per environment and grows with every test record, because test records stay); `NAME FREE`.

## Step 2. Build the package (offline)
A rule with **no accounting** (`AccountingFlag=N`), so no business unit, ledger or GL segments are needed (VERIFIED accepted):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key CE_CASHFLOW_MAPPING_RULE.csv=RuleName \
  --row "CE_CASHFLOW_MAPPING_RULE.csv|RuleName=<NAME>|Description=<NAME> test rule, on no bank account|AccountingFlag=N|ActiveFlag=Y|BankTrxType=<TTYPE>|StmtTrxType=<TTYPE>|TrxCode=<TCODE>|LegalEntityIdentifier=<LE>"
```
Audit columns, `BuName`, `LedgerName`, `GlCashSegments`, `GlOffsetSegments`, `SearchField`, `SearchStringTxt`, `TrxnSubtypeCode` stay empty (VERIFIED). Expect `CE_CASHFLOW_MAPPING_RULE.csv: 1 row(s)` and `ZIP: <path>`.
Rules with accounting (GUESS, not tested): `AccountingFlag=Y` also needs `BuName`, `LedgerName` and the cash and offset account segments (`GlCashSegments`, `GlOffsetSegments`: one segment value per line, as in the export) of a ledger tied to LE.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CREATION_RULES --task-name "Manage Bank Statement Transaction Creation Rules" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: `Business object: Bank Statement Transaction Creation Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_TRANSACTION_CREATION_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key CE_CASHFLOW_MAPPING_RULE.csv=RuleName \
  --expect CE_CASHFLOW_MAPPING_RULE.csv=<NAME>
```
`RESULT: PASS` (VERIFIED) = added 1 (NAME), removed 0, changed 0. Rules others add between the two exports also show as added; PASS still holds while NAME is added and nothing is removed or changed.
To see your row's values (safe columns only):
```bash
python -I -c "import csv,sys; [print({k:v for k,v in r.items() if v and k not in ('CreatedBy','LastUpdatedBy','LastUpdateLogin')}) for r in csv.DictReader(open(sys.argv[1]+'/CE_CASHFLOW_MAPPING_RULE.csv',encoding='utf-8-sig')) if r['RuleName']==sys.argv[2]]" "<RUN>/export_after/unz" <NAME>
```
Expect AccountingFlag N, ActiveFlag Y, your TCODE, TTYPE and LE (VERIFIED).

## Rules and limits
1. New rules only, on no bank account; never change an existing rule (a rule on a bank account creates transactions for that account).
2. Use only your own legal entity and your own transaction code.
3. Test rules stay (no CSV delete).
4. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | own legal entity `GAPFILL_AB_B14_LE1`; own code `GAPFILL_AB_C1_TC1` (type MSC) |
| Export before | 2 files; 8 rows; NAME FREE |
| New rule | `GAPFILL_AB_C3_TR1`, no accounting |
| Import | ProcessId 100004744470145: 1 row processed, 0 failed |
| Export after | 8 -> 9 (your counts will be higher); RESULT: PASS |
