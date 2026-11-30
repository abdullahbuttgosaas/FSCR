---
skill_id: "gosaas.gap-fills.expenses.manage-card-expense-type-mapping-rules"
name: "Manage Corporate Card Expense Type Mapping Rules (GoSaaS gap fill)"
description: "Create a NEW corporate card expense type mapping rule (map type) with one code row, own codes only (task Manage Corporate Card Expense Type Mapping Rules), through FSCR's setup-task CSV export and import, then prove it with a second export. New mapping rules only, never used by a card program. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 03, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES"
task_name: "Manage Corporate Card Expense Type Mapping Rules"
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
  - "Read-only exports and REST reads; one CSV import that adds one new mapping rule (map type, its US translation and one code row). No card program uses it, so no card transaction changes. There is no delete by CSV: plan as if it stays."
---

# Manage Corporate Card Expense Type Mapping Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A corporate card expense type mapping rule maps the codes a card issuer sends (SIC codes, merchant category codes or MIS industry codes) to corporate card expense types (lookup `EXM_CARD_EXPENSE_TYPE`). A card program names one mapping rule. Each rule has a header (`EXM_MAP_TYPE`: from lookup type, to lookup type, default code), a translation row, and code rows (`ORA_EXM_MAP_CODE`: from code -> to code). (VERIFIED from the export; effect on card transactions: GUESS.)
Use this skill to add a **new** rule that maps an own test SIC code to an own test card expense type. Never send an existing rule name (it would update the rule and every program that uses it).

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME     = the new rule name (MapTypeCode): PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_X1
DESC     = a short description (no "|"), e.g. "<NAME> test mapping rule, not used"
FROMCODE = your OWN code of lookup type EXM_SIC_CODE (task Manage Standard Industrial Classification Codes,
           GoSaaS skill manage-sic-codes), e.g. GAPFILL_AB_X1S
TOCODE   = your OWN code of lookup type EXM_CARD_EXPENSE_TYPE (GoSaaS skill manage-corporate-card-expense-types)
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>`, `<DESC>`, `<FROMCODE>`, `<TOCODE>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An own code FROMCODE in lookup type `EXM_SIC_CODE`. Check it (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/EXM_SIC_CODE/child/lookupCodes" --query "q=LookupCode='<FROMCODE>'" --query onlyData=true --no-open-browser --output "<RUN>/chk_FROMCODE.json" > "<RUN>/chk_FROMCODE.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([(i['LookupCode'],i['EnabledFlag']) for i in d['items']] or 'NOT FOUND')" "<RUN>/chk_FROMCODE.json"
```
2. An own code TOCODE in lookup type `EXM_CARD_EXPENSE_TYPE`. Check it (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/EXM_CARD_EXPENSE_TYPE/child/lookupCodes" --query "q=LookupCode='<TOCODE>'" --query onlyData=true --no-open-browser --output "<RUN>/chk_TOCODE.json" > "<RUN>/chk_TOCODE.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([(i['LookupCode'],i['EnabledFlag']) for i in d['items']] or 'NOT FOUND')" "<RUN>/chk_TOCODE.json"
```
   Each check: `rc=0` and `[('<code>', 'Y')]` = it exists (VERIFIED). `NOT FOUND` = make it first with the named skill; do not go on.
3. The default code `MISCELLANEOUS` of `EXM_CARD_EXPENSE_TYPE` is seeded (VERIFIED: every existing rule uses it).

## Step 1. Read-only export (files, row counts, NAME free)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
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
names=[r['MapTypeCode'] for r in csv.DictReader(open(sys.argv[1]+'/EXM_MAP_TYPE.csv',encoding='utf-8-sig'))]
print('NAME TAKEN: pick another NAME' if sys.argv[2] in names else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 4 files: `ASM_SETUP_CSV_METADATA.xml`, `EXM_MAP_TYPE.csv` (5 rows on our environment), `EXM_MAP_TYPE_TRANSLATION.csv` (5), `ORA_EXM_MAP_CODE.csv` (1,910: the seeded SIC and MCC maps are exported); `NAME FREE`. Counts grow after tests.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key EXM_MAP_TYPE.csv=MapTypeCode \
  --row "EXM_MAP_TYPE.csv|FromLookupType=EXM_SIC_CODE|MapTypeCode=<NAME>|ToApplicationShortName=EXM|FromApplicationShortName=EXM|ToLookupType=EXM_CARD_EXPENSE_TYPE|DefaultLookupCode=MISCELLANEOUS|Description=<DESC>" \
  --row "EXM_MAP_TYPE_TRANSLATION.csv|EXM_MAP_TYPE.FromLookupType=EXM_SIC_CODE|EXM_MAP_TYPE.MapTypeCode=<NAME>|Description=<DESC>|Language=US|SourceLang=US" \
  --row "ORA_EXM_MAP_CODE.csv|EXM_MAP_TYPE.FromLookupType=EXM_SIC_CODE|EXM_MAP_TYPE.MapTypeCode=<NAME>|FromLookupCode=<FROMCODE>|MapTypeCode=<NAME>|FromLookupType=EXM_SIC_CODE|ToLookupCode=<TOCODE>"
```
Expect (VERIFIED): `EXM_MAP_TYPE.csv: 1 row(s)`, `EXM_MAP_TYPE_TRANSLATION.csv: 1 row(s)`, `ORA_EXM_MAP_CODE.csv: 1 row(s)`, then `ZIP: <path>` (a local path inside RUN: safe to report). The builder STOPs on a NAME already in the export or one that does not start with PREFIX. The parent columns `EXM_MAP_TYPE.FromLookupType` and `EXM_MAP_TYPE.MapTypeCode` tie the translation and code rows to the new header. Leave the audit columns empty (VERIFIED: accepted).

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES --task-name "Manage Corporate Card Expense Type Mapping Rules"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Corporate Card Expense Type Mapping Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Corporate Card Expense Type Mapping Code. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. The log counts only the header row; the compare in Step 4 proves the translation and code rows.

## Step 4. Read back (second export and compare)
Run this step also when the import failed: it proves whether anything changed. There is no REST resource for mapping rules (VERIFIED by the assessment: guessed names 404).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key EXM_MAP_TYPE.csv=MapTypeCode \
  --key EXM_MAP_TYPE_TRANSLATION.csv=EXM_MAP_TYPE.MapTypeCode+Language \
  --key ORA_EXM_MAP_CODE.csv=MapTypeCode+FromLookupType+FromLookupCode \
  --expect EXM_MAP_TYPE.csv=<NAME>
```
`RESULT: PASS` (VERIFIED) = each of the 3 files added 1 (NAME; NAME+US; NAME+EXM_SIC_CODE+FROMCODE), removed 0, changed 0.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Corporate Card Expense Type Mapping Rules**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. New rules only, own codes only. Never send an existing rule name or add code rows to an existing rule: card programs use them.
2. Never name the test rule in a card program unless the program is your own test program.
3. Test rules stay (no delete by CSV); record them.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | own codes `GAPFILL_AB_E1_SIC1` (EXM_SIC_CODE) and `GAPFILL_AB_E1_CET1` (EXM_CARD_EXPENSE_TYPE) |
| Export before | 4 files; 5 rules, 5 translations, 1,910 code rows; NAME FREE |
| New rule | `GAPFILL_AB_E3_MAP1`: EXM_SIC_CODE -> EXM_CARD_EXPENSE_TYPE, default MISCELLANEOUS, 1 code row SIC1 -> CET1 |
| Import | ProcessId 100004744454829: 1 row processed, 0 failed; 2 objects succeeded |
| Export after | 5 -> 6, 5 -> 6, 1,910 -> 1,911; compare PASS |
