---
skill_id: "gosaas.gap-fills.project-financial-management.manage-expenditure-types"
name: "Manage Expenditure Types (GoSaaS gap fill)"
description: "Add ONE new project expenditure type (with its expenditure type class, set assignment and translation) through FSCR's setup-task CSV export and import, by copying a working expenditure type of the same environment under a new name, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 4 (batch 08), 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_EXPENDITURE_TYPES"
task_name: "Manage Expenditure Types"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new expenditure type. Plan as if it stays (this skill never deletes)."
---

# Manage Expenditure Types (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
An expenditure type classifies project costs (for example labor hours). Each one belongs to an expenditure category, has a revenue category and a unit of measure, is assigned to one or more expenditure type classes (system linkages such as ST = straight time) and to reference data sets. The task export has 5 files (VERIFIED): `PJF_PROJECT_EXPENDITURE_TYPE.csv` (the type), `PJF_EXPENDITURE_TYPE_LINKAGE.csv` (classes), `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv` (set assignments), `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv` and `PJF_EXPENDITURE_TYPE_BU.csv` (tax codes per business unit).
Use this skill to add a **new** expenditure type. Do not use it to change, end-date or delete an existing one: a row with an existing name would update it.

## Placeholders
```text
FSCR    = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS    = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PY      = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX  = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME    = the new expenditure type name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS: the longest name seen in an export was 30)
DESC    = a short description. Default: "GoSaaS gap fill test expenditure type"
START   = start date, YYYY/MM/DD (e.g. 2026/01/01)
```
Pick a NAME that does not exist yet (Step 1 lists the existing ones). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls.
- **Never read the import log or the export metadata XML with cat, sed or grep**: they hold the environment name and the submitting user name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `compare_exports.py` prints the whole row as the key for files without a `--key`. Do not paste its "added:" lines into reports: some rows carry an audit user name. Report the counts and `RESULT:` only.
- FSCR's export and import file names start with the environment name; never copy them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_EXPENDITURE_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test.

## Sign-in
- Run FSCR scripts with their full path and `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`).
- On HTTP 401/403, or a call that hangs with no output, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **An expenditure category** (`ExpenditureCategoryName`). The copy keeps SOURCE's category. To use your own, create one first with `../manage-expenditure-categories/SKILL.md` and pass `--set "PJF_PROJECT_EXPENDITURE_TYPE.csv:ExpenditureCategoryName=<your category>"` (GUESS: not tested with a new category).
2. **A revenue category** (`RevenueCategoryCode`, a code of the lookup type `PJF_REVENUE_CATEGORY`, readable by REST `standardLookups/PJF_REVENUE_CATEGORY/child/lookupCodes`). The copy keeps SOURCE's code (VERIFIED). A new one can be made with `../manage-revenue-categories/SKILL.md`.
3. **A unit of measure** (`UnitOfMeasure1`, the unit's name as the export shows it, e.g. Hours). The copy keeps SOURCE's unit (VERIFIED).
4. **A reference data set** for the set assignment (`SetCode`, e.g. COMMON). Step 3 keeps only the COMMON row (VERIFIED).
5. **One working expenditure type** in the export to copy (Step 2). If the export is empty, STOP: this skill needs a working record (rows written in full are not covered).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_EXPENDITURE_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; [print(r[sys.argv[2]]) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/PJF_PROJECT_EXPENDITURE_TYPE.csv" ExpenditureTypeName
```
Expect 6 files: the metadata XML and the 5 CSV files above (the row-count command lists the 5 CSV files only). The last command prints the existing expenditure type names; NAME must not be among them. The export lists only types that were created or changed after implementation; seeded types may be missing (GUESS).

## Step 2. Pick a working record to copy (read only)
Choose SOURCE = one name printed at the end of Step 1 that has a set assignment row with SetCode COMMON and a linkage row with SystemLinkageFunction ST (straight time). Look at its rows without printing audit columns:
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv,glob,os
for f in sorted(glob.glob(sys.argv[1]+'/*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if sys.argv[2] in (r.get('ExpenditureTypeName'), r.get('PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName')):
            print(os.path.basename(f), {k:v for k,v in r.items() if v and k not in ('CreatedBy','LastUpdatedBy','LastUpdateLogin','CreationDate','LastUpdateDate')})" "<RUN>/export_before/unz" "<SOURCE>"
```
Expect one `PJF_PROJECT_EXPENDITURE_TYPE.csv` row, one or more `PJF_EXPENDITURE_TYPE_LINKAGE.csv` rows, one or more `_ST.csv` rows (keep COMMON only) and one US translation row (VERIFIED for SOURCE `Professional`: linkages OT and ST, set COMMON). Never copy a SOURCE whose name or description holds a customer or person name into a report.

## Step 3. Build the package (copy of SOURCE under NAME)
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --top PJF_PROJECT_EXPENDITURE_TYPE.csv --key ExpenditureTypeName --source "<SOURCE>" --new <NAME> --max-len 30 \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:Description=<DESC>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv:Description=<DESC>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:StartDateActive=<START>" \
  --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:StartDateActive=<START>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:EndDateActive=" --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:EndDateActive=" \
  --keep-rows "PJF_PROJECT_EXPENDITURE_TYPE_ST.csv:SetCode=COMMON"
```
The builder copies SOURCE's top row and every child row that points to it (column `PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName`), puts NAME in the key columns, clears the audit columns, keeps the metadata XML unchanged, writes every other file with its header only, and refuses a NAME without PREFIX, longer than 30, or already in the export (VERIFIED). Expect: `PJF_PROJECT_EXPENDITURE_TYPE.csv: 1 row(s)`, `PJF_EXPENDITURE_TYPE_LINKAGE.csv: <n> row(s)` (one per SOURCE class), `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv: 1 row(s)`, `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv: 1 row(s)`, `PJF_EXPENDITURE_TYPE_BU.csv: 0 row(s)` (or SOURCE's tax rows) and the ZIP path. If `_ST.csv` shows 0 rows, SOURCE has no COMMON set: pick another SOURCE.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_EXPENDITURE_TYPES --task-name "Manage Expenditure Types" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Total Objects Processed: 4`, `Total Objects Succeeded: 4`, `Total Objects Failed: 0`, `IMPORT: PASS` (business objects Project Expenditure Type, Class Linkage, Set, Tax Code).

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_EXPENDITURE_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key PJF_PROJECT_EXPENDITURE_TYPE.csv=ExpenditureTypeName --expect PJF_PROJECT_EXPENDITURE_TYPE.csv=<NAME> | grep -v "^   added:"
```
`RESULT: PASS` = nothing removed or changed in any file, and NAME is among the added rows of `PJF_PROJECT_EXPENDITURE_TYPE.csv` (VERIFIED). Expect the type, its linkage rows, the COMMON set row and the translation row added in their files (VERIFIED: added 1 / 2 / 1 / 1). There is no REST resource for expenditure type setup in this route (GUESS); the export compare is the proof.

## Rules and limits
1. New records only; never send an existing name and never import a full export.
2. Keep every file of the export in the package; the metadata XML unchanged.
3. The copy inherits SOURCE's category, revenue category, unit of measure and classes; change them only with `--set` values that exist in Oracle.
4. Test expenditure types stay (no delete). An end date can hide one later (GUESS, not tested).
Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 8 types, 9 linkage rows, 9 set rows, 8 translations, 0 tax rows |
| SOURCE | an existing labor type with classes OT and ST and set COMMON |
| New type | `FSCRT_AA_GF_ET1`, start 2026/01/01, description "GoSaaS gap fill test expenditure type" |
| Import | ProcessId 100004743530570: 4 objects processed, 0 failed, IMPORT PASS |
| Export after + compare | type added 1, linkage added 2, set added 1, translation added 1; removed 0, changed 0: RESULT PASS |
