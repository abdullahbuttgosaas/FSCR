---
skill_id: "gosaas.gap-fills.cash-management.manage-parse-rule-sets"
name: "Manage Parse Rule Sets (GoSaaS gap fill)"
description: "Create a NEW bank statement parse rule set with one rule (task Manage Parse Rule Sets) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 02, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_PARSE_RULE_SETS"
task_name: "Manage Parse Rule Sets"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new parse rule set with one rule, on no bank account, so no statement import uses it. No delete by CSV."
---

# Manage Parse Rule Sets (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
A parse rule set moves data from one bank statement line field into another during bank statement import (most often from the addenda text into a more specific field). Each rule has a sequence, a transaction code, a source field, a target field, the rule text and an overwrite flag. A set is used only when a bank account points to it.
Use this skill to **add a new parse rule set with one rule**, on no bank account. Never send an existing set name (key: update). There is no REST resource (VERIFIED: `cashParseRuleSets`, `cashParseRules`, `parseRuleSets` give HTTP 404); the second export is the read-back.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME  = the new set name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_PR1.
TCODE = a bank statement transaction code that is YOUR test code (PREFIX name). REQUIRED: without it the rule row is dropped silently (VERIFIED).
RULE  = the rule text in Oracle's syntax (below), e.g.  GAPFILL (X~)
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_PARSE_RULE_SETS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Rule syntax (Oracle doc "Overview of Parse Rule Sets", 26D; VERIFIED live for the example)
`[LITERAL](<MATCHING TOKEN> or <START-END>)[LITERAL]`: a literal that must match the source data exactly, then in brackets what to extract. Tokens: `N` a number, `.` decimal position, `X` an alphanumeric, `~` everything up to the end or the next literal; or positions `START-END` (END may be `~`). Doc examples: `RTE (N.NN)`, `Dt.(1-10)?Receipt`, `CPTY: (X~)`, `RTE(7-9)`.
VERIFIED refused with `CE_PR_INVALID_RULE ... You must correct the syntax for the parse rule to be valid`: `(GAPFILL)[ ]<ANUM>` and `(GAPFILL)[ ]<10X>` (literal in brackets, angle-bracket tokens). VERIFIED accepted: `GAPFILL (X~)`.

## Field codes (VERIFIED)
- `SourceField` = the statement-line interface column name: `ADDENDA_TXT` accepted (column of CE_STATEMENT_LINES_INT in Oracle's table docs). `ADDENDA` is refused: `FND_CMN_INVALID_ATTRB_API_SERV ... The value of the attribute SourceField isn't valid`.
- `TargetField` = `CUSTOMER_REFERENCE` accepted. Other targets: GUESS, take the column names of CE_STATEMENT_LINES_INT (for example `STRUCTURED_PAYMENT_REFERENCE`, `CONTRACT_IDENTIFICATION`); test one before you rely on it.

## Prerequisites
1. TCODE exists and is yours: make it with `<GAPS>/cash-management/manage-bank-statement-transaction-codes/SKILL.md` (task CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES) if you have none; its Step 1 prints `NAME TAKEN` for an existing code (the proof).

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_PARSE_RULE_SETS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['ParsingRuleSetName']) for r in csv.DictReader(open(d+'/ORA_CE_BANK_STMT_PARSE_RULE_SET.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 3 files: `ASM_SETUP_CSV_METADATA.xml`, `CE_BANK_STMT_PARSE_RULE.csv` (13 columns), `ORA_CE_BANK_STMT_PARSE_RULE_SET.csv` (8 columns); row counts (the count differs per environment and grows with every test record, because test records stay) (0 and 0 on our environment before the test); `NAME FREE`.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_CE_BANK_STMT_PARSE_RULE_SET.csv=ParsingRuleSetName \
  --key CE_BANK_STMT_PARSE_RULE.csv=ORA_CE_BANK_STMT_PARSE_RULE_SET.ParsingRuleSetName \
  --row "ORA_CE_BANK_STMT_PARSE_RULE_SET.csv|ParsingRuleSetName=<NAME>|Description=<NAME> test parse rule set, on no bank account|ActiveFlag=Y" \
  --row "CE_BANK_STMT_PARSE_RULE.csv|ORA_CE_BANK_STMT_PARSE_RULE_SET.ParsingRuleSetName=<NAME>|ParseRule=<RULE>|SourceField=ADDENDA_TXT|TargetField=CUSTOMER_REFERENCE|TrxCode=<TCODE>|ActiveFlag=Y|SequenceNum=1|OverwriteFlag=N"
```
Expect `CE_BANK_STMT_PARSE_RULE.csv: 1 row(s)`, `ORA_CE_BANK_STMT_PARSE_RULE_SET.csv: 1 row(s)`, `ZIP: <path>`. Audit columns stay empty (VERIFIED).

## Step 3. Import
Approval: the person must approve the environment, the task, NAME and TCODE before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_PARSE_RULE_SETS --task-name "Manage Parse Rule Sets" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: `Business object: Bank Statement Parsing Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Bank Statement Parsing Rule Set. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.
**The log is not proof:** without `TrxCode` the log looks exactly like this, the set is created, but the rule row is dropped (VERIFIED). Only Step 4 proves the rule.

## Step 4. Read back (second export and compare)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_PARSE_RULE_SETS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_CE_BANK_STMT_PARSE_RULE_SET.csv=ParsingRuleSetName --key CE_BANK_STMT_PARSE_RULE.csv=ORA_CE_BANK_STMT_PARSE_RULE_SET.ParsingRuleSetName+SequenceNum \
  --expect ORA_CE_BANK_STMT_PARSE_RULE_SET.csv=<NAME> --expect CE_BANK_STMT_PARSE_RULE.csv=<NAME>+1
```
`RESULT: PASS` = set file added 1 (NAME), rule file added 1 (`<NAME>+1`), removed 0, changed 0. `NOT FOUND` for the rule = the rule was dropped: check TCODE, do not just import again (the set already exists; a second import with the same set row and the rule added updates only your own set, VERIFIED: set changed 0).

## Rules and limits
1. Only new sets, on no bank account. Never edit an existing set (a set on a bank account changes how statements load).
2. Test sets and rules stay (no CSV delete).
3. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Try | Change | ProcessId | Result |
|---|---|---|---|
| 1 | rule `(GAPFILL)[ ]<ANUM>`, source ADDENDA | 100004744459332 | refused CE_PR_INVALID_RULE; nothing created |
| 2 | rule `(GAPFILL)[ ]<10X>` | 100004743500950 | refused CE_PR_INVALID_RULE; nothing created |
| 3 | rule `GAPFILL (X~)` (doc syntax) | 100004744460246 | refused: SourceField not valid; nothing created |
| 4 | source `ADDENDA_TXT` | 100004744460259 | log PASS; set `GAPFILL_AB_C2_PR1` created (0 -> 1), rule NOT in export (dropped) |
| 5 | + `TrxCode=GAPFILL_AB_C1_TC1` (own code), same set row | 100004744459359 | log PASS; rule added (0 -> 1), set changed 0; RESULT: PASS |
