---
skill_id: "gosaas.gap-fills.project-financial-management.manage-burden-structures"
name: "Manage Burden Structures (GoSaaS gap fill)"
description: "Add ONE new burden structure through FSCR's setup-task CSV export and import (rows written in full), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 8 (batch 16), 2026-12-04. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_BURDEN_STRUCTURES"
task_name: "Manage Burden Structures"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new burden structure. Plan as if it stays (this skill never deletes)."
---

# Manage Burden Structures (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-04) · **GUESS** = judgment, not tested.

## What it is and when to use
A burden structure groups burden cost codes into cost bases and says which expenditure types each cost base burdens. Burden schedules are built on a structure. This skill adds a **new** additive structure with one cost base, one cost code and one expenditure type, written in full (the export is empty on a clean environment).
The export lists every burden structure and its rows (0 rows on a clean environment, VERIFIED).
Use this skill to add a **new** burden structure. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new burden structure name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test burden structure"
START    = a start date in the export's format (YYYY/MM/DD), e.g. 2026/01/01
STYPE    = the structure type MEANING (lookup PJF_BURDEN_STRUCTURE_TYPE), e.g. Additive (the column holds the meaning, not the code)
COSTBASE = a burden cost base (task Manage Burden Cost Bases), yours if possible
BASETYPE = that cost base's type, e.g. INDIRECT COST (with the space)
COSTCODE = a burden cost code (task Manage Burden Cost Codes), a test code if possible
ETYPE    = an expenditure type (task Manage Expenditure Types), one of your test types
```
Pick a NAME that does not exist yet (Step 1 says whether it is free). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls. Use bash (in zsh an unquoted variable holding two words stays one argument).
- **Never read the import log or the export metadata XML with cat, sed or grep**, and never list `import_result` with `ls`: the log holds the environment name and the submitting user name, and FSCR's output file names start with the environment name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); Step 5 filters them out. Never paste them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- A call "hangs" when it has not returned after 10 minutes (output goes to a file; exports and imports wait up to 500 seconds by design).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_BURDEN_STRUCTURES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **A burden cost base** (task Manage Burden Cost Bases, `PJF_MANAGE_BURDEN_COST_BASES`).
2. **A burden cost code** (task Manage Burden Cost Codes, `PJF_MANAGE_BURDEN_COST_CODES`).
3. **An expenditure type** (task Manage Expenditure Types, `PJF_MANAGE_EXPENDITURE_TYPES`).
4. **The structure type meaning** (lookup `PJF_BURDEN_STRUCTURE_TYPE`).
Step 2 reads all four (VERIFIED). Use `DefaultOvrSchFlag = N` so the structure never becomes the default for override schedules (GUESS). This structure is the next link of the burden chain (cost base, structure, schedule) that Manage Burden Schedules and Manage Project Types: Burdening Options need.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_BURDEN_STRUCTURES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/PJF_BURDEN_STRUCTURE.csv" IndStructureName "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJF_BURDEN_STRUCTURE.csv` (IndStructureName, Description, IndStructureTypeMeaning, DefaultOvrSchFlag, OverrideSchFlag, StartDateActive, EndDateActive), `ORA_PROJECT_COST_BASE_ASSIGNMENT.csv` (cost bases in the structure), `PJF_COST_BASE_COST_CODE.csv` (burden cost codes per cost base, with precedence) and `PJF_COST_BASE_EXPENDITURE_TYPE.csv` (expenditure types per cost base). If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Read the prerequisites (read only)
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code PJF_MANAGE_BURDEN_COST_BASES --data --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/cb" > "<RUN>/cb.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/cb"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code PJF_MANAGE_BURDEN_COST_CODES --data --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/cc" > "<RUN>/cc.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/cc"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code PJF_MANAGE_EXPENDITURE_TYPES --data --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/et" > "<RUN>/et.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/et"
<PY> -I -c "import sys,csv; [print('cost base |', r['CostBase'], '|', r['CostBaseType']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/cb/unz/PJF_COST_BASE.csv"
<PY> -I -c "import sys,csv; [print('cost code |', r['IndCostCode']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/cc/unz/PJF_IND_COST_CODE.csv"
<PY> -I -c "import sys,csv; [print('exp type |', r['ExpenditureTypeName']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/et/unz/PJF_PROJECT_EXPENDITURE_TYPE.csv"
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJF_BURDEN_STRUCTURE_TYPE/child/lookupCodes --query onlyData=true --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output "<RUN>/lookup_PJF_BURDEN_STRUCTURE_TYPE.json"
<PY> -I -c "import json,sys; [print(i['LookupCode'], '=', i['Meaning'], i['EnabledFlag']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/lookup_PJF_BURDEN_STRUCTURE_TYPE.json"
```
Pick COSTBASE (and its BASETYPE), COSTCODE and ETYPE from the lists, preferably your own test records; if you have no cost base or cost code, make one with the gap skills `manage-burden-cost-bases` and `manage-burden-cost-codes` (VERIFIED: the worked example used a test cost base and a test cost code). The last command prints the structure types (code = meaning, enabled flag): STYPE is the **meaning**, e.g. `Additive` (VERIFIED).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --key PJF_BURDEN_STRUCTURE.csv=IndStructureName \
  --row "PJF_BURDEN_STRUCTURE.csv|IndStructureName=<NAME>|Description=<DESC>|IndStructureTypeMeaning=<STYPE>|DefaultOvrSchFlag=N|OverrideSchFlag=Y|StartDateActive=<START>" \
  --row "ORA_PROJECT_COST_BASE_ASSIGNMENT.csv|PJF_BURDEN_STRUCTURE.IndStructureName=<NAME>|IndStructureName=<NAME>|CostBase=<COSTBASE>|CostBaseType=<BASETYPE>" \
  --row "PJF_COST_BASE_COST_CODE.csv|PJF_BURDEN_STRUCTURE.IndStructureName=<NAME>|ORA_PROJECT_COST_BASE_ASSIGNMENT.CostBase=<COSTBASE>|IndStructureName=<NAME>|CostBase=<COSTBASE>|IndCostCode=<COSTCODE>|Precedence=1" \
  --row "PJF_COST_BASE_EXPENDITURE_TYPE.csv|PJF_BURDEN_STRUCTURE.IndStructureName=<NAME>|ORA_PROJECT_COST_BASE_ASSIGNMENT.CostBase=<COSTBASE>|IndStructureName=<NAME>|CostBase=<COSTBASE>|ExpenditureTypeName=<ETYPE>"
```
Expect 1 row in each of the four CSV files and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged. These export files have no audit columns (VERIFIED). The builder writes the export's headers with only the given columns filled, keeps every other file with its header only, and refuses a key that does not start with PREFIX or that is already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_BURDEN_STRUCTURES --task-name "Manage Burden Structures" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Burden Structure. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, the cost base cost code, cost base expenditure type and cost base assignment objects `Completed successfully`, `Total Objects Processed: 4`, `Total Objects Succeeded: 4`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_BURDEN_STRUCTURES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_BURDEN_STRUCTURE.csv=IndStructureName | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_BURDEN_STRUCTURE.csv" IndStructureName "<NAME>" "OverrideSchFlag=Y" "DefaultOvrSchFlag=N"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_COST_BASE_COST_CODE.csv" PJF_BURDEN_STRUCTURE.IndStructureName "<NAME>" "IndCostCode=<COSTCODE>"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_COST_BASE_EXPENDITURE_TYPE.csv" PJF_BURDEN_STRUCTURE.IndStructureName "<NAME>" "ExpenditureTypeName=<ETYPE>"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem; VERIFIED).
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run prints the row count, `(ok)` on every column line it checks (a run without columns prints none) and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new burden structure that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-04 (VERIFIED).

## Worked example (VERIFIED, 2026-12-04). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| New record | `FSCRT_AA_GF_BS1`, Additive, cost base FSCRT_AA_GF_CB1 (INDIRECT COST), a test cost code, expenditure type FSCRT_AA_GF_ET1 |
| Import | ProcessId 100004743570550: 4 objects processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
