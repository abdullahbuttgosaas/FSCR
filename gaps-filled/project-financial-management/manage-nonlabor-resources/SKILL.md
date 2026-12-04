---
skill_id: "gosaas.gap-fills.project-financial-management.manage-nonlabor-resources"
name: "Manage Nonlabor Resources (GoSaaS gap fill)"
description: "Add ONE new nonlabor resource through FSCR's setup-task CSV export and import (rows written in full), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 8 (batch 16), 2026-12-04. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_NONLABOR_RESOURCES"
task_name: "Manage Nonlabor Resources"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new nonlabor resource. Plan as if it stays (this skill never deletes)."
---

# Manage Nonlabor Resources (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-04) · **GUESS** = judgment, not tested.

## What it is and when to use
A nonlabor resource is an asset or pool (a vehicle, a machine) whose usage is charged to projects; it belongs to an expenditure type with the **Usages** class. This skill adds a **new** nonlabor resource without organizations, written in full (the export is empty on a clean environment).
The export lists every nonlabor resource (0 rows on a clean environment, VERIFIED).
Use this skill to add a **new** nonlabor resource. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new nonlabor resource name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test nonlabor resource"
START    = a start date in the export's format (YYYY/MM/DD), e.g. 2026/01/01
ETYPE    = an expenditure type with the Usages class (system linkage USG): yours, made in Step 2 if none exists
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
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_NONLABOR_RESOURCES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **An expenditure type with the Usages class** (`USG`; task Manage Expenditure Types, `PJF_MANAGE_EXPENDITURE_TYPES`): Step 2 finds one of yours or makes one (VERIFIED).
Nothing else for a resource without organizations (VERIFIED). Organization rows (`PJF_NON_LABOR_RESOURCE_ORG.csv`) were not tried (GUESS: they need an existing project expenditure organization).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_NONLABOR_RESOURCES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/PJF_NON_LABOR_RESOURCE.csv" NlrName "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJF_NON_LABOR_RESOURCE.csv` (NlrName, Description, ExpenditureTypeName, EquipmentResourceFlag, StartDateActive, EndDateActive, Attribute*), `PJF_NON_LABOR_RESOURCE_ORG.csv` (owning organizations, optional) and `PJF_NON_LABOR_RESOURCE_TRANSLATION.csv`. If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Find or make an expenditure type with the Usages class
Oracle refuses any other class: `PJF_NLR_EXP_TYPE_NOT_USAGES: You must assign only expenditure types with the Usages expenditure type class to nonlabor resources` (VERIFIED). List the expenditure types and their classes (read only):
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code PJF_MANAGE_EXPENDITURE_TYPES --data --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/et" > "<RUN>/et.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/et"
<PY> -I -c "import sys,csv; [print(r['PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName'], '|', r['SystemLinkageFunction']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/et/unz/PJF_EXPENDITURE_TYPE_LINKAGE.csv"
```
Each line is `expenditure type | class`. If one of **your** test types has class `USG`, set ETYPE to it and go to Step 3. If none has, make one: a copy of a working expenditure type that has a COMMON set row and an `ST` class row, with only that class row kept and changed to `USG` (VERIFIED: refused when the source had no COMMON set, `PJF_EXPTYPE_AT_LEAST_ONE_SET`). ETYPE = PREFIX + short name, SOURCE = that working type:
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \
  --export-dir "<RUN>/et/unz" --out "<RUN>/et_payload/new.zip" --prefix "<PREFIX>" --top PJF_PROJECT_EXPENDITURE_TYPE.csv --key ExpenditureTypeName --source "<SOURCE>" --new "<ETYPE>" --max-len 30 \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:Description=<DESC>" --set "PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv:Description=<DESC>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:StartDateActive=<START>" --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:StartDateActive=<START>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:EndDateActive=" --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:EndDateActive=" \
  --keep-rows "PJF_EXPENDITURE_TYPE_LINKAGE.csv:SystemLinkageFunction=ST" --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:SystemLinkageFunction=USG" \
  --keep-rows "PJF_PROJECT_EXPENDITURE_TYPE_ST.csv:SetCode=COMMON"
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code PJF_MANAGE_EXPENDITURE_TYPES --task-name "Manage Expenditure Types" --zip-file "<RUN>/et_payload/new.zip" --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/et_import" > "<RUN>/et_import.out" 2>&1; echo "rc=$?"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/et_import"
```
Expect the builder to print 1 row for the type, the linkage, the `_ST` file and the translation (0 for `_BU`), and the log to show the 4 expenditure-type objects `Completed successfully`, `Total Objects Failed: 0`, `IMPORT: PASS` (VERIFIED). If `_ST` shows 0 rows, SOURCE has no COMMON set: pick another SOURCE.

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --key PJF_NON_LABOR_RESOURCE.csv=NlrName \
  --row "PJF_NON_LABOR_RESOURCE.csv|NlrName=<NAME>|Description=<DESC>|ExpenditureTypeName=<ETYPE>|EquipmentResourceFlag=N|StartDateActive=<START>" \
  --row "PJF_NON_LABOR_RESOURCE_TRANSLATION.csv|PJF_NON_LABOR_RESOURCE.NlrName=<NAME>|NlrName=<NAME>|Description=<DESC>|Language=US|SourceLang=US"
```
Expect `PJF_NON_LABOR_RESOURCE.csv: 1 row(s)`, `PJF_NON_LABOR_RESOURCE_ORG.csv: 0 row(s)` and `PJF_NON_LABOR_RESOURCE_TRANSLATION.csv: 1 row(s)` and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged. These export files have no audit columns (VERIFIED). The builder writes the export's headers with only the given columns filled, keeps every other file with its header only, and refuses a key that does not start with PREFIX or that is already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_NONLABOR_RESOURCES --task-name "Manage Nonlabor Resources" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Nonlabor Resource. Status: Completed successfully`, `Business object: Project Nonlabor Resource Organization. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, and then `IMPORT: FAIL`: that last line is a false alarm of the log reader for this object (the log also holds a second `A total of 0 rows were processed` line). Judge the import by `Total Objects Failed: 0` and by Step 5 (VERIFIED: the resource was created). The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_NONLABOR_RESOURCES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_NON_LABOR_RESOURCE.csv=NlrName | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_NON_LABOR_RESOURCE.csv" NlrName "<NAME>" "ExpenditureTypeName=<ETYPE>" "EquipmentResourceFlag=N"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem; VERIFIED).
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run prints the row count, `(ok)` on every column line it checks (a run without columns prints none) and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new nonlabor resource that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-04 (VERIFIED).

## Worked example (VERIFIED, 2026-12-04). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| New record | `FSCRT_AA_GF_NL2`, expenditure type FSCRT_AA_GF_ETU2, no organizations |
| Import | ProcessId 100004743571336: resource 1 row processed, organization file 0 rows, 0 failed; Total Objects Failed: 0 (the reader then printed its false `IMPORT: FAIL`) |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
| Earlier try (same day) | `FSCRT_AA_GF_NL1` (ProcessId 100004743568602) on a type with classes OT and ST: `PJF_NLR_EXP_TYPE_NOT_USAGES`, refused, nothing created |
| Prerequisite | expenditure type `FSCRT_AA_GF_ETU2` (ProcessId 100004743570448), class USG; try `ETU1` (100004743569773) refused with `PJF_EXPTYPE_AT_LEAST_ONE_SET` (source had no COMMON set), nothing created |
