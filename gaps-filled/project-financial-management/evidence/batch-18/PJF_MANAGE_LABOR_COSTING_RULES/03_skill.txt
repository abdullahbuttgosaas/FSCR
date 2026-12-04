---
skill_id: "gosaas.gap-fills.project-financial-management.manage-labor-costing-rules"
name: "Manage Labor Costing Rules (GoSaaS gap fill)"
description: "Add ONE new labor costing rule (rows written in full, costing method read live by REST) through FSCR's setup-task CSV export and import, then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 7 (AB), 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_LABOR_COSTING_RULES"
task_name: "Manage Labor Costing Rules"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new record. Plan as if it stays (this skill never deletes)."
---

# Manage Labor Costing Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
A labor costing rule (compensation rule set) says how labor cost is calculated for project costing: by rates or by an extension. This skill adds ONE **new** rule with costing method `LABOR_RATES` (no overtime rows). A rule that nothing uses changes nobody's costing.
Do not use it to change, end-date or delete an existing record: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new rule set name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; 19 characters VERIFIED)
START    = a start date in the export's format, e.g. 2026/01/01
METHOD   = a costing method code (lookup PJF_LABOR_COSTING_METHOD), e.g. LABOR_RATES
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (Windows Git Bash; write paths as `E:/...`, never `/e/...`). Shell variables do not survive between tool calls. Use bash.
- **Never print the import log, the export metadata XML or FSCR's `*.out` files whole** (they hold the environment name and the submitting user name). Read the import log only with `read_import_log.py` (Step 4). FSCR's output file names start with the environment name: never copy them into a report.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); the steps filter them out with `grep -v "^   added:"`.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- A call "hangs" when it has not returned after 10 minutes; exports and imports wait up to 400 seconds by design.
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run the read-back step, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again.
- Build the ZIP from the export of THIS task. A ZIP built from the export of a sister task is refused with HTTP 400 (VERIFIED), because the metadata inside names the task.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser > "<RUN>/login.log" 2>&1`. Port 8765 must be free. The person finishes the browser page. Never print `login.log` (it holds the sign-in address).
- Never print tokens, the server address or user names.

## Prerequisites
1. **A costing method code** (`CostingMethod`, lookup `PJF_LABOR_COSTING_METHOD`), read live in Step 2.
Nothing else (VERIFIED). Do not add overtime rows (they need expenditure types and payroll elements; GUESS).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_LABOR_COSTING_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r['CompRuleSetName'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[2] in c else 'free')" "<RUN>/export_before/unz/PJF_LABOR_COSTING_RULE.csv" "<NAME>"
```
Expect `ZIP written` and these files (VERIFIED): `PJF_LABOR_COSTING_RULE.csv` (CompRuleSetName, CostingMethod, StartDateActive, EndDateActive, Meaning, LookupType, LookupCode), `PJF_OVERTIME_EXPENDITURE_TYPE.csv` and `PJF_OVERTIME_PROCESSING.csv`; 0 rows on a clean environment, or one rule row per earlier run of this skill (the 'Counts grow' note above).

## Step 2. Read the costing method codes (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJF_LABOR_COSTING_METHOD/child/lookupCodes --query onlyData=true --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output "<RUN>/lookup_method.json" > "<RUN>/rest1.out" 2>&1
<PY> -I -c "import json,sys; [print(i['LookupCode'], '=', i['Meaning'], i['EnabledFlag']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/lookup_method.json"
```
VERIFIED codes: `LABOR_COST_EXTN` = Extension and `LABOR_RATES` = Rates, both enabled. Use an enabled code; remember its MEANING (`Rates`).

## Step 3. Build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --key PJF_LABOR_COSTING_RULE.csv=CompRuleSetName \
  --row "PJF_LABOR_COSTING_RULE.csv|CompRuleSetName=<NAME>|CostingMethod=<METHOD>|StartDateActive=<START>|LookupType=PJF_LABOR_COSTING_METHOD|LookupCode=<METHOD>|Meaning=<MEANING>"
```
Expect `PJF_LABOR_COSTING_RULE.csv: 1 row(s)` and the ZIP path (VERIFIED). **Fill `LookupType`, `LookupCode` and `Meaning` too**: with only `CostingMethod` filled Oracle refuses with `You must provide a value for the CostingMethod attribute` (VERIFIED, ProcessId 100004744542397).

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_LABOR_COSTING_RULES --task-name "Manage Labor Costing Rules" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Project Labor Costing Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, the two overtime objects completed successfully, `Total Objects Succeeded: 3`, `IMPORT: PASS`.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_LABOR_COSTING_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_LABOR_COSTING_RULE.csv=CompRuleSetName | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/PJF_LABOR_COSTING_RULE.csv" CompRuleSetName "<NAME>" "CostingMethod=<METHOD>"
```
PASS = `added 1` on `PJF_LABOR_COSTING_RULE.csv`, `removed 0, changed 0` everywhere, `RESULT: PASS`, `CHECK: PASS` (VERIFIED).

## Rules and limits
1. New rule sets only; never send an existing name.
2. The test rule stays (no delete). A rule set no project type or person uses changes nobody's costing.
3. Tested on one environment, release 11.13.26.10.0, on 2026-12-05 (VERIFIED).

## Worked example (VERIFIED, 2026-12-05). Do not reuse this name.
| Step | Result |
|---|---|
| Export before | the three CSV files, 0 rows each |
| Try 1 | `GAPFILL_AB_PF18_LC1` with only CostingMethod: refused, ProcessId 100004744542397, nothing created |
| New record | `GAPFILL_AB_PF18_LC2`, method LABOR_RATES |
| Import | ProcessId 100004743574260: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | one rule row added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
