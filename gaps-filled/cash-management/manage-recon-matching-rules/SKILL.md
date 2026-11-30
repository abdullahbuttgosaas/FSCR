---
skill_id: "gosaas.gap-fills.cash-management.manage-recon-matching-rules"
name: "Manage Bank Statement Reconciliation Matching Rules (GoSaaS gap fill)"
description: "Create a NEW bank statement reconciliation matching rule that is in no rule set (task Manage Bank Statement Reconciliation Matching Rules) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 01, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES"
task_name: "Manage Bank Statement Reconciliation Matching Rules"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new matching rule, in no rule set, so no reconciliation uses it. No delete by CSV."
---

# Manage Bank Statement Reconciliation Matching Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A matching rule tells automatic bank reconciliation how to match statement lines to system transactions: the sources (Payables, Receivables, Cash Management, external, Payroll, GL), the match type (1:1, 1:M, M:1, M:M) and the attributes that must agree (amount, date, reference, type). A rule does nothing until it is added to a reconciliation rule set that a bank account uses.
Use this skill to **add a new rule that is in no rule set**. Never send an existing rule name (it is the key: update). There is no REST resource (VERIFIED: `cashReconciliationMatchingRules`, `cashMatchingRules`, `cashBankStatementReconciliationRules` give HTTP 404), so the second export is the read-back.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the new rule name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_MR1.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
None. The rule is not added to any rule set. Step 1 proves NAME is free.

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['MatchingRuleName']) for r in csv.DictReader(open(d+'/CE_RECONCILIATION_RULE.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml`, `CE_RECONCILIATION_RULE.csv` (23 columns; seeded rules start with `ORA_`); `NAME FREE`.

## Step 2. Build the package (offline)
A 1:1 rule for Payables payments that must match on amount only (the simplest pattern found in existing rows):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key CE_RECONCILIATION_RULE.csv=MatchingRuleName \
  --row "CE_RECONCILIATION_RULE.csv|MatchingRuleName=<NAME>|Description=<NAME> test rule, in no rule set|ActiveFlag=Y|AmountMatchFlag=Y|ApSourceFlag=Y|ArSourceFlag=N|CeSourceFlag=N|DateMatchFlag=N|ExtSourceFlag=N|MatchType=1:1|PaySourceFlag=N|ReferenceIdMatchFlag=N|TypeMatchFlag=N|GlSourceFlag=N"
```
Every flag is given (Y or N); `ActiveFlagAsBoolean`, `JoinCondition`, `StmtGroupby`, `TrxGroupby` and audit columns stay empty (VERIFIED). Expect `CE_RECONCILIATION_RULE.csv: 1 row(s)` and `ZIP: ...`.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES --task-name "Manage Bank Statement Reconciliation Matching Rules" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED): `Business object: Bank Statement Automatic Reconciliation Matching Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, totals 1 / 1 / 0, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key CE_RECONCILIATION_RULE.csv=MatchingRuleName \
  --expect CE_RECONCILIATION_RULE.csv=<NAME>
```
`RESULT: PASS` (VERIFIED) = added 1 (NAME), removed 0, changed 0.

## Rules and limits
1. New rules only; never change seeded `ORA_` rules or others' rules.
2. Do not add the rule to a rule set that a real bank account uses; for a test rule set use skill `manage-recon-rule-sets` (own set).
3. Test rules stay (no CSV delete).
4. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 2 files; 25 rows; NAME FREE |
| New rule | `GAPFILL_AB_C1_MR1`, 1:1, Payables, amount |
| Import | ProcessId 100004743500828: 1 row processed, 0 failed |
| Export after | 25 -> 26; compare RESULT: PASS |
