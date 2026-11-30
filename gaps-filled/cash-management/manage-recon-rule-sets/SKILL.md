---
skill_id: "gosaas.gap-fills.cash-management.manage-recon-rule-sets"
name: "Manage Bank Statement Reconciliation Rule Sets (GoSaaS gap fill)"
description: "Create a NEW bank statement reconciliation rule set from your own test matching and tolerance rules (task Manage Bank Statement Reconciliation Rule Sets) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 02, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_BANK_STATEMENT_RECONCILIATION_RULE_SETS"
task_name: "Manage Bank Statement Reconciliation Rule Sets"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new rule set with one item. The set is on no bank account, so no reconciliation uses it. No delete by CSV."
---

# Manage Bank Statement Reconciliation Rule Sets (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
A reconciliation rule set is an ordered list of matching rules, each with an optional tolerance rule. A bank account points to one rule set; automatic reconciliation then tries the rules in order. A rule set does nothing until a bank account uses it.
Use this skill to **add a new rule set made of your own test rules**, on no bank account. Never send an existing rule set name (key: update) and never put a real bank account on it. There is no REST resource for rule sets (VERIFIED: `cashReconciliationRuleSets`, `cashRuleSets` give HTTP 404); the second export is the read-back. (The REST bank account describe lists a rule-set LOV, but bank accounts are not part of this skill.)

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the new rule set name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_RS1.
MRULE = an existing matching rule that is YOUR test rule (PREFIX name).
TRULE = an existing tolerance rule that is YOUR test rule (PREFIX name).
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_RULE_SETS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. MRULE exists: make it with `<GAPS>/cash-management/manage-recon-matching-rules/SKILL.md` (task CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES) if you have none.
2. TRULE exists: make it with `<GAPS>/cash-management/manage-recon-tolerance-rules/SKILL.md` (task CE_MANAGE_BANK_STATEMENT_RECONCILIATION_TOLERANCE_RULES) if you have none.
   Rules are not in this task's export, so check them in their own task's export (Step 1 of those skills prints `NAME TAKEN` when the rule exists: that is the proof here). Use only your own rules.

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_RULE_SETS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['RulesetName']) for r in csv.DictReader(open(d+'/CE_RECONCILIATION_RULE_SET.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 3 files: `ASM_SETUP_CSV_METADATA.xml`, `CE_RECONCILIATION_RULE_SET.csv` (8 columns), `ORA_CE_RECONCILIATION_RULE_SET_ITEM.csv` (9 columns); row counts (the count differs per environment and grows with every test record, because test records stay); `NAME FREE`.

## Step 2. Build the package (offline)
One set with one item (order 1):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key CE_RECONCILIATION_RULE_SET.csv=RulesetName \
  --key ORA_CE_RECONCILIATION_RULE_SET_ITEM.csv=CE_RECONCILIATION_RULE_SET.RulesetName \
  --row "CE_RECONCILIATION_RULE_SET.csv|RulesetName=<NAME>|Description=<NAME> test rule set, on no bank account|NextRuleOrder=2" \
  --row "ORA_CE_RECONCILIATION_RULE_SET_ITEM.csv|CE_RECONCILIATION_RULE_SET.RulesetName=<NAME>|MatchingRuleName=<MRULE>|ToleranceRuleName=<TRULE>|MatchingRuleOrder=1"
```
`NextRuleOrder` = 2 for a one-item set (VERIFIED accepted). Oracle does not keep the value sent: the read-back shows `NextRuleOrder=3` for sets made this way (VERIFIED on 2 test sets), while sets made on screen show the last order + 1. This is not a change to your record and the compare still says PASS. Audit columns stay empty. Expect `CE_RECONCILIATION_RULE_SET.csv: 1 row(s)`, `ORA_CE_RECONCILIATION_RULE_SET_ITEM.csv: 1 row(s)`, `ZIP: <path>`.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_RULE_SETS --task-name "Manage Bank Statement Reconciliation Rule Sets" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: `Business object: Bank Statement Automatic Reconciliation Matching Rule Set. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Bank Statement Reconciliation Rule Set Item. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_BANK_STATEMENT_RECONCILIATION_RULE_SETS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key CE_RECONCILIATION_RULE_SET.csv=RulesetName --key ORA_CE_RECONCILIATION_RULE_SET_ITEM.csv=CE_RECONCILIATION_RULE_SET.RulesetName+MatchingRuleName \
  --expect CE_RECONCILIATION_RULE_SET.csv=<NAME> --expect ORA_CE_RECONCILIATION_RULE_SET_ITEM.csv=<NAME>+<MRULE>
```
`RESULT: PASS` (VERIFIED) = set file added 1 (NAME), item file added 1 (`<NAME>+<MRULE>`), removed 0 and changed 0 in both. Sets others add between the two exports also show as added; PASS still holds while your keys are added and nothing is removed or changed.

## Rules and limits
1. Only your own test rules in your own new set; never edit an existing set (a set used by a bank account changes how that account reconciles).
2. Never assign the set to a bank account in a test.
3. Test sets stay (no CSV delete).
4. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | own rules `GAPFILL_AB_C1_MR1` (matching) and `GAPFILL_AB_C1_TL1` (tolerance) |
| Export before | 3 files; 9 sets, 9 items; NAME FREE |
| New set | `GAPFILL_AB_C2_RS1`, one item (order 1) |
| Import | ProcessId 100004743505263: 1 row processed, 0 failed; 2 objects succeeded |
| Export after | sets 9 -> 10, items 9 -> 10 (your counts will be higher); RESULT: PASS |
