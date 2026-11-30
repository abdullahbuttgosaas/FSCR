---
skill_id: "gosaas.gap-fills.expenses.manage-card-expense-types-mapping"
name: "Manage Corporate Card Expense Types Mapping (GoSaaS gap fill)"
description: "Create ONE own expense report template with ONE expense type on ONE OWN test business unit and map ONE own corporate card expense type code to that expense type (task Manage Corporate Card Expense Types Mapping), in one FSCR setup-task CSV import, then prove it with a second export. Own test business units only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 06, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING"
task_name: "Manage Corporate Card Expense Types Mapping"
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
  - "Read-only exports and REST reads; one CSV import that adds one expense template (card mapping on), one expense type (category MISC) and one card expense type mapping, all on an own test business unit nobody uses. There is no delete by CSV: plan as if they stay (a template can be given an inactive date on the page)."
---

# Manage Corporate Card Expense Types Mapping (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no skill for this task. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
Card expense type mapping says which expense type a card charge gets, per expense report template: rows of `EXM_CARD_EXP_TYPE_MAP.csv` (parent template `EXM_EXPENSE_TEMPLATE.BuName` + `EXM_EXPENSE_TEMPLATE.Name`, `CardExpenseTypeCode`, `AutomaticItemizationFlag`, `Name` = the expense type name). The task exports the whole expense template package (10 CSV files: templates, types, itemization, policy and project maps). VERIFIED from the export.
Templates belong to a business unit, so this skill makes an **own template with one own type on an own test business unit**, and maps an **own** card expense type code to it, all in one import. Never add a mapping to a real template: it changes how card charges of real people are typed.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it FIRST: mkdir -p "<RUN>"   then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"
       The check must print the OK line. (Run it only after mkdir: on a folder that does not exist it prints OK too and proves nothing.)
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU = the name of your OWN test business unit (starts with PREFIX), e.g. GAPFILL_AB_X1BU
TPL = the new template name = PREFIX + short name, e.g. GAPFILL_AB_X1_TPL1
TYP = the new expense type name = PREFIX + short name, e.g. GAPFILL_AB_X1_TYP1
CARDTYPE = an OWN code of lookup EXM_CARD_EXPENSE_TYPE (made with GoSaaS skill manage-corporate-card-expense-types), e.g. GAPFILL_AB_X1_CET1
START = the start date, YYYY/MM/DD (today), e.g. 2026/11/30
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<BU>`, `<TPL>`, `<TYP>`, `<CARDTYPE>`, `<START>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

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
2. An own card expense type code CARDTYPE (GoSaaS skill `manage-corporate-card-expense-types`). Check it (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/EXM_CARD_EXPENSE_TYPE/child/lookupCodes --query limit=500 --query onlyData=true --no-open-browser --output "<RUN>/cet.json" > "<RUN>/cet.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; i=[x for x in json.load(open(sys.argv[1]))['items'] if x['LookupCode']==sys.argv[2]]; print(i and (i[0]['LookupCode'], i[0].get('EnabledFlag')) or 'NOT FOUND')" "<RUN>/cet.json" <CARDTYPE>
```
   Expect `rc=0` and `('<CARDTYPE>', 'Y')` (VERIFIED). `NOT FOUND` = make the code first; do not go on.
3. BU must have no template yet, and TPL and TYP must be new: Step 1 and the Step 2 builder check them.

## Step 1. Read-only export (files, row counts, BU check)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING --data \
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
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_before/unz/EXM_EXPENSE_TEMPLATE.csv" BuName=<BU> --must-be-zero
```
Expect (VERIFIED): `ZIP written`; the metadata XML and 10 CSV files: `EXM_CARD_EXP_TYPE_MAP`, `EXM_EXPENSE_TEMPLATE`, `EXM_EXPENSE_TYPE`, `EXM_EXPENSE_TYPE_ITEMIZATION`, `EXM_PROJECT_EXP_TYPE_MAP`, `ORA_EXM_EXP_TYPE_ENTERT_POL_MAP`, `ORA_EXM_EXP_TYPE_PASS_NAME_MAP`, `ORA_EXM_EXP_TYPE_PREFER_MAP`, `ORA_EXM_EXP_TYPE_PREF_AGNCY`, `ORA_EXM_POL_EXP_TYPE_MAP` (on our run 11 / 22 / 82 / 53 / 0 / 2 / 0 / 0 / 0 / 6 rows in that order; each test adds rows); then `0 row(s) for BuName=<BU>`. `STOP` = BU already has a template: pick another own test unit.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key EXM_EXPENSE_TEMPLATE.csv=Name --key EXM_EXPENSE_TYPE.csv=Name \
  --row "EXM_EXPENSE_TEMPLATE.csv|BuName=<BU>|Name=<TPL>|Description=<TPL> test template|StartDate=<START>|AllowRcptMissingFlag=Y|CashReceiptReqFlag=N|CcReceiptReqFlag=N|DispRcptViolationFlag=N|EnableCcMappingFlag=Y|NegativeRcptReqFlag=N|DescriptionBehaviourCode=DISABLED|LocationBehaviourCode=DISABLED|MerchantBehaviourCode=DISABLED|NumOfDaysBehaviourCode=DISABLED|ExpenseTypeName=<TYP>" \
  --row "EXM_EXPENSE_TYPE.csv|EXM_EXPENSE_TEMPLATE.BuName=<BU>|EXM_EXPENSE_TEMPLATE.Name=<TPL>|BuName=<BU>|TemplateName=<TPL>|Name=<TYP>|StartDate=<START>|CategoryCode=MISC|ReceiptRequiredFlag=T|DispRcptViolationFlag=T|EnableProjectsFlag=N|ItemizationBehaviourCode=DISABLED|ItemizationOnlyFlag=N|CcReceiptRequiredFlag=T|NegativeRcptReqCode=T|PrepaidFlag=N" \
  --row "EXM_CARD_EXP_TYPE_MAP.csv|EXM_EXPENSE_TEMPLATE.BuName=<BU>|EXM_EXPENSE_TEMPLATE.Name=<TPL>|CardExpenseTypeCode=<CARDTYPE>|AutomaticItemizationFlag=N|Name=<TYP>"
```
- `EnableCcMappingFlag=Y` needs a default expense type: `ExpenseTypeName=<TYP>` on the template row. Without it the import refuses the whole template: `EXM_SUTEM_DFLT_CC_TYPE_ERR You must enter a default expense type to enable corporate card expense type defaulting`, nothing created (VERIFIED, our try 1). Every existing template with card mapping on has it set (VERIFIED).
- The type row is a child of the template (`EXM_EXPENSE_TEMPLATE.*` parent columns) and the map row too. Account (`Segment1`) and `LedgerName` stay empty: VERIFIED accepted on a unit with no ledger. Flag values `T` copied from existing types (VERIFIED accepted).
- Expect (VERIFIED): `EXM_CARD_EXP_TYPE_MAP.csv: 1 row(s)`, `EXM_EXPENSE_TEMPLATE.csv: 1 row(s)`, `EXM_EXPENSE_TYPE.csv: 1 row(s)`, the other seven files `0 row(s)`, then `ZIP: <path>`. The builder STOPs on a TPL or TYP already in the export or not starting with PREFIX; on `STOP`, do not import.

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING --task-name "Manage Corporate Card Expense Types Mapping" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Expense Type Mapping Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed` (the log counts only the template; type and mapping are inside it), `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`. Step 4 is the proof for the type and the mapping.

## Step 4. Read back (second export and compare)
Run this step also when the import failed. REST `expenseTemplates` is documented, but the export shows every row of the package and is the read-back here.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key EXM_EXPENSE_TEMPLATE.csv=BuName+Name --key EXM_EXPENSE_TYPE.csv=BuName+TemplateName+Name \
  --key EXM_CARD_EXP_TYPE_MAP.csv=EXM_EXPENSE_TEMPLATE.BuName+EXM_EXPENSE_TEMPLATE.Name+CardExpenseTypeCode \
  --key EXM_EXPENSE_TYPE_ITEMIZATION.csv=BuName+ExpTemplateName+Name \
  --key ORA_EXM_POL_EXP_TYPE_MAP.csv=EXM_EXPENSE_TYPE.BuName+EXM_EXPENSE_TYPE.TemplateName+EXM_EXPENSE_TYPE.Name+PolicyName \
  --key ORA_EXM_EXP_TYPE_ENTERT_POL_MAP.csv=EXM_EXPENSE_TYPE.BuName+EXM_EXPENSE_TYPE.TemplateName+EXM_EXPENSE_TYPE.Name \
  --expect EXM_EXPENSE_TEMPLATE.csv=<BU>+<TPL> --expect EXM_EXPENSE_TYPE.csv=<BU>+<TPL>+<TYP> \
  --expect EXM_CARD_EXP_TYPE_MAP.csv=<BU>+<TPL>+<CARDTYPE>
```
`RESULT: PASS` (VERIFIED) = template, type and mapping files each added 1 (yours), every file removed 0 and changed 0. Files with no `--key` are compared by whole row (VERIFIED: they showed added 0).

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Corporate Card Expense Types Mapping**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Own test business units and own templates only; never add a mapping to an existing template.
2. One import makes the template, the type and the mapping; templates of other GoSaaS skills (for example audit rules by expense templates and types) can reuse this template.
3. Test rows stay (no delete by CSV); record them.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Try 1 | ProcessId 100004743500205: refused `EXM_SUTEM_DFLT_CC_TYPE_ERR` (no `ExpenseTypeName`); export after: nothing created |
| Try 2 | ProcessId 100004743500274: template `GAPFILL_AB_E6_TPL1`, type `GAPFILL_AB_E6_TYP1` on `GAPFILL_AB_B15_BU3`, mapping of own code `GAPFILL_AB_E1_CET1`; compare PASS (templates 22 -> 23, types 82 -> 83, maps 11 -> 12) |
