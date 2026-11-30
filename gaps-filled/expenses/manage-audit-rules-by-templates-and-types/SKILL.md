---
skill_id: "gosaas.gap-fills.expenses.manage-audit-rules-by-templates-and-types"
name: "Manage Expense Report Audit Rules by Expense Templates and Types (GoSaaS gap fill)"
description: "Create ONE expense-type audit rule set with ONE rule (own template + own expense type + amount) on ONE OWN test business unit and assign it to that unit (task Manage Expense Report Audit Rules by Expense Templates and Types), in one FSCR setup-task CSV import, then prove it with a second export. Own test business units and own templates only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 06, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_AUDIT_RULES_BY_TEMPLATES_AND_TYPES"
task_name: "Manage Expense Report Audit Rules by Expense Templates and Types"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one rule set, one rule line (amount limit on an own expense type) and the rule set assignment to an own test business unit nobody uses. There is no delete by CSV: plan as if they stay."
---

# Manage Expense Report Audit Rules by Expense Templates and Types (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no skill for this task. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
An audit rule by expense template and type sends a report to audit when an expense of a given type is above an amount. It is three rows of the shared audit package: the rule set `ORA_EXM_EXPENSE_TYPE_RULE_SET.csv` (`BuName`, `Name`, `Description`), its rule lines `EXM_EXPENSE_TYPE_RULE.csv` (parent `ORA_EXM_EXPENSE_TYPE_RULE_SET.BuName/.Name`, `ExpRuleSetName`, `ExpTemplateName`, `ExpTypeName`, `Amount`, `CurrencyCode`, optional `Period` + `CumulativeAmount`) and its assignment `ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN.csv` (parent, `Name`, `BuName`, `EffectiveStartDate`, `RuleSetType` `EXPENSE_TYPE`). VERIFIED from the export.
Use it only on an **own test business unit** with an **own template and type** on that unit (GoSaaS skill `manage-card-expense-types-mapping` makes both). Never on a real unit: an assignment changes which of its reports are audited.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it FIRST: mkdir -p "<RUN>"   then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"
       The check must print the OK line. (Run it only after mkdir: on a folder that does not exist it prints OK too and proves nothing.)
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU = the name of your OWN test business unit (starts with PREFIX), e.g. GAPFILL_AB_X1BU
TPL, TYP = your OWN expense template and expense type names on BU (they must exist), e.g. GAPFILL_AB_X1_TPL1, GAPFILL_AB_X1_TYP1
SET = the new rule set name = PREFIX + short name, e.g. GAPFILL_AB_X1_ATR1
AMOUNT = the audit amount, e.g. 999999;  CUR = the currency code, e.g. USD
START = the assignment start date, YYYY/MM/DD (today), e.g. 2026/11/30
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<BU>`, `<TPL>`, `<TYP>`, `<SET>`, `<AMOUNT>`, `<CUR>`, `<START>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object AND only the LAST row-total line; for this task that last line is a `0 rows` line, so the reader prints `IMPORT: FAIL` with exit code 1 even on success: see Step 3). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_AUDIT_RULES_BY_TEMPLATES_AND_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An own test business unit BU (GoSaaS Common Features skill `test-business-unit`). Check it (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" /hcmRestApi/resources/11.13.18.05/organizations --query "q=Name='<BU>'" --query onlyData=true --no-open-browser --output "<RUN>/bu.json" > "<RUN>/bu.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([(i.get('Name'),i.get('Status'),i.get('ClassificationCode')) for i in d['items']] or 'NOT FOUND')" "<RUN>/bu.json"
```
   Expect (VERIFIED) `rc=0` and `[('<BU>', 'A', 'FUN_BUSINESS_UNIT')]`. `NOT FOUND` = make it first; do not go on. Run `rest_call.py` **without** `-I` (FSCR sign-in needs packages from the user site on Windows). To look at an error safely: `sed -E 's#https?://[^ "]+#<URL>#g' "<RUN>/bu.out" | tail -3`.
2. An own template TPL with an own expense type TYP on BU (GoSaaS skill `manage-card-expense-types-mapping`). Check it with a read-only export of that task (folder `<RUN>/tpl_check`):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/tpl_check" > "<RUN>/tpl_check.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/tpl_check"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/tpl_check/unz/EXM_EXPENSE_TYPE.csv" BuName=<BU> TemplateName=<TPL> Name=<TYP>
```
   Expect `ZIP written` and `1 row(s) for BuName=<BU> + TemplateName=<TPL> + Name=<TYP>` (VERIFIED). `0 row(s)` = make the template and type first; do not go on.
3. BU must have no expense-type rule set yet and SET must be new: Step 1 and the Step 2 builder check them.

## Step 1. Read-only export (files, row counts, BU check)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_AUDIT_RULES_BY_TEMPLATES_AND_TYPES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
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
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_before/unz/ORA_EXM_EXPENSE_TYPE_RULE_SET.csv" BuName=<BU> --must-be-zero
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_before/unz/ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN.csv" BuName=<BU> --must-be-zero
```
Expect (VERIFIED): `ZIP written`; the metadata XML and 5 CSV files: `EXM_AUDIT_RULE`, `EXM_EXPENSE_TYPE_RULE`, `ORA_EXM_AUDIT_RULE_ASSIGN`, `ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN`, `ORA_EXM_EXPENSE_TYPE_RULE_SET` (on our run 10 / 2 / 7 / 1 / 2 rows in that order; each test adds rows); then `0 row(s) ...` twice. `STOP` = pick another own unit.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_EXM_EXPENSE_TYPE_RULE_SET.csv=Name \
  --row "ORA_EXM_EXPENSE_TYPE_RULE_SET.csv|BuName=<BU>|Name=<SET>|Description=<SET> test rule set" \
  --row "EXM_EXPENSE_TYPE_RULE.csv|ORA_EXM_EXPENSE_TYPE_RULE_SET.BuName=<BU>|ORA_EXM_EXPENSE_TYPE_RULE_SET.Name=<SET>|ExpRuleSetName=<SET>|ExpTemplateName=<TPL>|ExpTypeName=<TYP>|Amount=<AMOUNT>|CurrencyCode=<CUR>" \
  --row "ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN.csv|ORA_EXM_EXPENSE_TYPE_RULE_SET.BuName=<BU>|ORA_EXM_EXPENSE_TYPE_RULE_SET.Name=<SET>|Name=<SET>|BuName=<BU>|EffectiveStartDate=<START>|RuleSetType=EXPENSE_TYPE"
```
Expect (VERIFIED): `EXM_AUDIT_RULE.csv: 0 row(s)`, `EXM_EXPENSE_TYPE_RULE.csv: 1 row(s)`, `ORA_EXM_AUDIT_RULE_ASSIGN.csv: 0 row(s)`, `ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN.csv: 1 row(s)`, `ORA_EXM_EXPENSE_TYPE_RULE_SET.csv: 1 row(s)`, then `ZIP: <path>`. `STOP` = SET exists or does not start with PREFIX: do not import. Leave `Period`, `CumulativeAmount`, `MigrationFlag` and the audit columns empty (VERIFIED accepted).

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_AUDIT_RULES_BY_TEMPLATES_AND_TYPES --task-name "Manage Expense Report Audit Rules by Expense Templates and Types" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. What we saw (VERIFIED): `Expense Type Audit Rule`, `Expense Type Audit Rule Assignments` and `Expense Type Audit Rule Set` each `Status: Completed successfully`, lines `A total of 1 rows were processed. 0 rows of them failed` and `A total of 0 rows were processed. 0 rows of them failed`, `Total Objects Processed: 3`, `Total Objects Succeeded: 3`, `Total Objects Failed: 0` — and then **`IMPORT: FAIL`** (the reader also ends with exit code 1). That FAIL and exit code are expected here; do not stop on them: `read_import_log.py` judges only the LAST row total, which is the `0 rows` line of an object whose row is counted inside another one. With 3 succeeded and 0 failed objects, go on: Step 4 is the proof. A real failure shows `Completed with errors`, `Total Objects Failed` above 0 or a `Message Code` line.

## Step 4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_AUDIT_RULES_BY_TEMPLATES_AND_TYPES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key EXM_AUDIT_RULE.csv=Name --key ORA_EXM_AUDIT_RULE_ASSIGN.csv=BuName+Name \
  --key EXM_EXPENSE_TYPE_RULE.csv=ExpRuleSetName+ExpTypeName --key ORA_EXM_EXPENSE_TYPE_RULE_SET.csv=BuName+Name \
  --key ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN.csv=BuName+Name \
  --expect ORA_EXM_EXPENSE_TYPE_RULE_SET.csv=<BU>+<SET> --expect EXM_EXPENSE_TYPE_RULE.csv=<SET>+<TYP> \
  --expect ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN.csv=<BU>+<SET>
```
`RESULT: PASS` (VERIFIED) = rule set, rule line and assignment each added 1 (yours), the two audit-rule files added 0, removed 0 and changed 0 everywhere.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Expense Report Audit Rules by Expense Templates and Types**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Own test business units, own templates and types only; one rule set per test unit.
2. The audit package is shared by three tasks (Audit Rules, Audit Selection Rules, this one): run their imports one after the other.
3. Test rows stay (no delete by CSV); record them.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | own unit `GAPFILL_AB_B15_BU3`, own template `GAPFILL_AB_E6_TPL1` and type `GAPFILL_AB_E6_TYP1` |
| Import | ProcessId 100004743497378: rule set `GAPFILL_AB_E6_ATR1`, amount 999999 USD; 3 objects Completed successfully (reader printed IMPORT: FAIL, see Step 3) |
| Read back | rule sets 2 -> 3, rules 2 -> 3, assignments 1 -> 2, compare PASS |
