---
skill_id: "gosaas.gap-fills.project-financial-management.manage-financial-plan-types"
name: "Manage Financial Plan Types (GoSaaS gap fill)"
description: "Add ONE new financial plan type (budget or forecast template with its planning options) through FSCR's setup-task CSV export and import, by copying a working non-default plan type under a new name, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 4 (batch 08), 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJO_MANAGE_FINANCIAL_PLAN_TYPES"
task_name: "Manage Financial Plan Types"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new financial plan type. Plan as if it stays (this skill never deletes)."
---

# Manage Financial Plan Types (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
A financial plan type is the template for project budgets or forecasts: its class (budget or forecast), approval flags, currency and calculation options. The export has 8 files (VERIFIED): `PJO_FINANCIAL_PLAN_TYPE.csv`, `PJO_FINANCIAL_PLAN_TYPE_TRANSLATION.csv`, `PJO_PLAN_OPTION_GEN_OPT.csv` (planning options), `ORA_PJO_FIN_PLAN_TYPE_EXCEL_OPT.csv`, `ORA_PJO_FIN_PLAN_TYPE_SET_ASMT.csv` (reference set), `ORA_PJO_FIN_PLAN_TYPE_XCC_OPT.csv`, `PJO_PLAN_OPTION_CUR_SETTING.csv` and `PJO_PLAN_OPTION_RATE_SCH.csv`.
Use this skill to add a **new** financial plan type. Do not use it to change, end-date or delete an existing one: a row with an existing name would update it.

## Placeholders
```text
FSCR    = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS    = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PY      = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX  = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME    = the new financial plan type name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS: Oracle allows longer names; 30 keeps it short)
DESC    = a short description. Default: "GoSaaS gap fill test financial plan type"
```
Pick a NAME that does not exist yet (Step 1 lists the existing ones). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls.
- **Never read the import log or the export metadata XML with cat, sed or grep**: they hold the environment name and the submitting user name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `compare_exports.py` prints the whole row as the key for files without a `--key`. Do not paste its "added:" lines into reports: some rows carry an audit user name. Report the counts and `RESULT:` only.
- FSCR's export and import file names start with the environment name; never copy them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJO_MANAGE_FINANCIAL_PLAN_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test.

## Sign-in
- Run FSCR scripts with their full path and `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`).
- On HTTP 401/403, or a call that hangs with no output, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **One working plan type** in the export to copy (Step 2). Our environment had the 6 standard ones (VERIFIED).
2. **A reference data set** (`SetCode`, e.g. COMMON) on SOURCE's set assignment row; the copy keeps it (VERIFIED).
3. **No rate schedules or currencies** are needed when SOURCE has none (VERIFIED: 0 rows in the rate-schedule and currency files). If SOURCE has rate schedule rows, they name rate schedules that must exist (GUESS).
Never copy a SOURCE with `DefaultFinPlanTypeFlag=Y`, an approved flag `Y` or a primary-forecast flag (`PrimaryCostForecastFlag`, `PrimaryRevForecastFlag`) `Y` without changing them to N in Step 3: a second default, approved or primary plan type changes how other people's projects are planned (GUESS; Step 3 sets all of them to N).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJO_MANAGE_FINANCIAL_PLAN_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; [print(r[sys.argv[2]]) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/PJO_FINANCIAL_PLAN_TYPE.csv" Name
```
Expect 9 files: the metadata XML and the 8 CSV files above. The last command prints the existing plan type names; NAME must not be among them.

## Step 2. Pick a working record to copy (read only)
Choose SOURCE = one name printed at the end of Step 1 that is a forecast or budget type with `DefaultFinPlanTypeFlag` N (VERIFIED with a cost-only forecast type). Look at its rows without printing audit columns:
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv,glob,os
for f in sorted(glob.glob(sys.argv[1]+'/*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if sys.argv[2] in (r.get('Name'), r.get('PJO_FINANCIAL_PLAN_TYPE.Name')):
            print(os.path.basename(f), {k:v for k,v in r.items() if v and k not in ('CreatedBy','LastUpdatedBy','LastUpdateLogin','CreationDate','LastUpdateDate')})" "<RUN>/export_before/unz" "<SOURCE>"
```
Expect one top row, one translation row, one planning-option row, one Excel-option row and one set-assignment row (VERIFIED). Note SOURCE's `PlannedForCode` (e.g. COST); it stays the same in the copy.

## Step 3. Build the package (copy of SOURCE under NAME)
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --top PJO_FINANCIAL_PLAN_TYPE.csv --key Name --source "<SOURCE>" --new <NAME> --max-len 30 \
  --set "PJO_FINANCIAL_PLAN_TYPE.csv:Description=<DESC>" \
  --set "PJO_FINANCIAL_PLAN_TYPE_TRANSLATION.csv:Description=<DESC>" \
  --set "PJO_FINANCIAL_PLAN_TYPE.csv:DefaultFinPlanTypeFlag=N" \
  --set "PJO_FINANCIAL_PLAN_TYPE.csv:ApprovedCostPlanTypeFlag=N" --set "PJO_FINANCIAL_PLAN_TYPE.csv:ApprovedRevPlanTypeFlag=N" \
  --set "PJO_PLAN_OPTION_GEN_OPT.csv:ApprovedCostPlanTypeFlag=N" --set "PJO_PLAN_OPTION_GEN_OPT.csv:ApprovedRevPlanTypeFlag=N" \
  --set "PJO_FINANCIAL_PLAN_TYPE.csv:PrimaryCostForecastFlag=N" --set "PJO_FINANCIAL_PLAN_TYPE.csv:PrimaryRevForecastFlag=N" \
  --set "PJO_PLAN_OPTION_GEN_OPT.csv:PrimaryCostForecastFlag=N" --set "PJO_PLAN_OPTION_GEN_OPT.csv:PrimaryRevForecastFlag=N"
```
The builder copies SOURCE's top row and every child row that points to it (column `PJO_FINANCIAL_PLAN_TYPE.Name`), puts NAME in the key columns, clears the audit columns, keeps the metadata XML unchanged, writes every other file with its header only, and refuses a NAME without PREFIX, longer than 30, or already in the export (VERIFIED). Expect: `PJO_FINANCIAL_PLAN_TYPE.csv: 1 row(s)`, translation 1, `PJO_PLAN_OPTION_GEN_OPT.csv: 1`, `ORA_PJO_FIN_PLAN_TYPE_EXCEL_OPT.csv: 1`, `ORA_PJO_FIN_PLAN_TYPE_SET_ASMT.csv: 1`, the other 3 files 0 (for a SOURCE like ours), and the ZIP path.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJO_MANAGE_FINANCIAL_PLAN_TYPES --task-name "Manage Financial Plan Types" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): 7 business objects (Project Financial Plan Type, Planning Option Currency Setting, Planning Generation Option, Planning Option Rate Schedule, Plan Type Excel Option, Plan Type Set Assignment, Budgetary Control Option) `Completed successfully`; `Total Objects Processed: 7`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJO_MANAGE_FINANCIAL_PLAN_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key PJO_FINANCIAL_PLAN_TYPE.csv=Name --expect PJO_FINANCIAL_PLAN_TYPE.csv=<NAME> | grep -v "^   added:"
```
`RESULT: PASS` = nothing removed or changed in any file, and NAME is among the added rows of `PJO_FINANCIAL_PLAN_TYPE.csv` (VERIFIED). Expect 1 row added in the top, translation, planning-option, Excel-option and set-assignment files (VERIFIED). The import also fills a few option columns with defaults; that is normal.

## Rules and limits
1. New records only; never send an existing name and never import a full export.
2. Keep every file of the export in the package; the metadata XML unchanged.
3. The new plan type must never become the default, an approved or a primary-forecast plan type (Step 3 sets those flags to N).
4. Test plan types stay (no delete). An end date (`EndDate`) can retire one later (GUESS, not tested).
Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 6 plan types (the standard cost/revenue budget and forecast types); on your environment the count is higher by one for each earlier run of this skill (VERIFIED: 7 in the fresh test) |
| SOURCE | a cost-only forecast type (default N, approved N, PlannedForCode COST) |
| New plan type | `FSCRT_AA_GF_FP1`, description "GoSaaS gap fill test financial plan type" |
| Import | ProcessId 100004743530678: 7 objects processed, 0 failed, IMPORT PASS |
| Export after + compare | 1 row added in each of 5 files; removed 0, changed 0: RESULT PASS |
