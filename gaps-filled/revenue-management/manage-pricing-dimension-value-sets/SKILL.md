---
skill_id: "gosaas.gap-fills.revenue-management.manage-pricing-dimension-value-sets"
name: "Manage Pricing Dimension Value Sets for Revenue Management (GoSaaS gap fill)"
description: "Create ONE new independent value set with one value for Revenue Management pricing dimensions through FSCR's setup-task CSV export and import, then prove it with a second export and REST valueSets. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 02, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_VALUE_SETS"
task_name: "Manage Pricing Dimension Value Sets for Revenue Management"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. A value set may stay for good; nothing uses it until a pricing dimension band set or structure refers to it. No delete by CSV."
---

# Manage Pricing Dimension Value Sets for Revenue Management (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
Pricing dimension value sets hold the values (for example band names or zones) that Revenue Management pricing dimensions use. This skill creates one NEW independent character value set with one value. The skills `manage-pricing-dimension-structures` and `manage-pricing-dimension-bands` (same folder) use such a value set as their prerequisite.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new value set code: PREFIX + short upper-case suffix; at most 30 characters (GUESS; 17 characters were VERIFIED)
IDENT  = the value set identifier: letters and digits only, first letter lower case (for example `gapfillAbRv2Vs1`)
VALUE  = the one value to create, for example `Low`
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_VALUE_SETS --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
None. The record stands alone (VERIFIED).

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_VALUE_SETS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and 6 CSVs: `FND_APP_FLEX_VALUE_SET.csv` (value sets, 2 rows in our test), `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv` (values, 2 rows) and four validation / related-value files with 0 rows. Read the module id the value set rows carry and check NAME is free:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; rows=list(csv.DictReader(open(sys.argv[1]+'/FND_APP_FLEX_VALUE_SET.csv',encoding='utf-8-sig'))); print(len(rows),'value sets; NAME taken:', any(r['ValueSetCode']==sys.argv[2] for r in rows)); print('ModuleId', sorted({r['ModuleId'] for r in rows}))" "<RUN>/export_before/unz" <NAME>
```
Use the printed `ModuleId` as MODULE_ID (VERIFIED: one value). If the export has no row, STOP and report (the module id of this task's value sets is needed).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key FND_APP_FLEX_VALUE_SET.csv=ValueSetCode \
  --row "FND_APP_FLEX_VALUE_SET.csv|ValueSetCode=<NAME>|ModuleId=<MODULE_ID>|ValueSetIdentifier=<IDENT>|Description=<NAME> test value set|ValidationType=INDEP|ValueDataType=VARCHAR2|ValueSubtype=TEXT|MaximumLength=30|UppercaseOnlyFlag=N|ZeroFillFlag=N|SecurityEnabledFlag=N" \
  --row "ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv|FND_APP_FLEX_VALUE_SET.ValueSetCode=<NAME>|Value=<VALUE>|Description=<VALUE>|EnabledFlag=Y|SummaryFlag=N|SortOrder=1"
```
Expect (VERIFIED): `FND_APP_FLEX_VALUE_SET.csv: 1 row(s)`, `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv: 1 row(s)`, the other four files `0 row(s)`, `ZIP: ...`. Leave dates and audit columns empty (VERIFIED).

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_VALUE_SETS --task-name "Manage Pricing Dimension Value Sets for Revenue Management"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Application Flexfield Value Set. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (value set + value), `IMPORT: PASS`.

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_VALUE_SETS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FND_APP_FLEX_VALUE_SET.csv=ValueSetCode --key ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv=FND_APP_FLEX_VALUE_SET.ValueSetCode \
  --expect FND_APP_FLEX_VALUE_SET.csv=<NAME>
python -B "<GAPS>/revenue-management/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<NAME>'" --query onlyData=true --no-open-browser --output "<RUN>/vs_after.json" > "<RUN>/rest.log" 2>&1
python -I -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); print(d['count'], [(i['ValueSetCode'],i['ValidationType'],i['ValueDataType']) for i in d['items']])" "<RUN>/vs_after.json"
```
`RESULT: PASS` = nothing removed or changed, and your key is among the added rows (VERIFIED). Rows of other people's test records (same prefix) may also show as added if they were made after your before-export. If the compare says there is no export in a folder, that means "export again", not "the import failed". The REST read must print `1 [('<NAME>', 'INDEP', 'VARCHAR2')]` (VERIFIED).

## Rules and limits
1. New value sets only; never send an existing value set code (it would update it).
2. Tested: independent, character, text, maximum length 30, one value. Other types (number, table-validated) are GUESS.
3. Test records stay (no delete by CSV).
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Export before | 2 value sets, 2 values |
| New value set | `GAPFILL_AB_RV2_VS1` (INDEP, VARCHAR2, TEXT, 30) with value `Low` |
| Import | ProcessId 100004744534649: 2 rows processed, 0 failed |
| Read back | value sets 2 -> 3, values 2 -> 3, existing changed 0: `RESULT: PASS`; REST `valueSets` count 1 |
