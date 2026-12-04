---
skill_id: "gosaas.gap-fills.project-financial-management.manage-project-standard-cost-collection-flexfield-grants-management"
name: "Manage Project Standard Cost Collection Flexfield: Grants Management (GoSaaS gap fill)"
description: "Add ONE new, disabled context with one text segment to the Project descriptive flexfield through FSCR's setup-task CSV export and import, then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 8 (AB), 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD"
task_name: "Manage Project Standard Cost Collection Flexfield: Grants Management"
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

# Manage Project Standard Cost Collection Flexfield: Grants Management (GoSaaS gap fill)

> **STATUS: FAILED (not loadable yet).** Three tries were refused by Oracle with FND-2637: the column was not registered for `PROJECTS_STD_COST_COLLECTION`. Cause and next step: section 'Known blocker'. The steps are written in full and are correct once a registered column is known.

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
This task manages the flexfield `PROJECTS_STD_COST_COLLECTION`: Project Costing Details (the project standard cost collection flexfield, shared by the 6 standard cost collection tasks). This skill adds ONE **new** context (disabled, so no screen shows it) with ONE text segment, using GoSaaS's `dff_context_package.py`. The flexfield's own row is sent unchanged (a child row is processed only with its parent in the same ZIP).
Do not use it to change, end-date or delete an existing record: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
DFF      = PROJECTS_STD_COST_COLLECTION (the flexfield code; VERIFIED by REST)
CTX      = the new context code: PREFIX + short name, upper case letters, digits and _
SEG      = the new segment code: PREFIX + short name
COL      = a REGISTERED column of the flexfield, e.g. (none found) (VERIFIED; the helper refuses one used by a global segment). Oracle refuses an unregistered column with FND-2637 and creates nothing: build again with another column and a NEW CTX/SEG name
VS       = an existing character value set, e.g. Text 150 (read live in Step 2)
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
0. **The flexfield's own row, read live (VERIFIED).** Until a first user context exists this task's export is empty (every file has 0 rows), so the builder takes the flexfield row from REST:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='PROJECTS_STD_COST_COLLECTION'" --query onlyData=true --no-open-browser --output "<RUN>/parent.json" > "<RUN>/parent.log" 2>&1
```
Expect one row with `ProtectedFlag N` (`MSYS_NO_PATHCONV=1` is needed in Git Bash, else the call fails with an 'Invalid HTTPS authority' error).
1. **The flexfield** `PROJECTS_STD_COST_COLLECTION` (VERIFIED by REST; it appears in the export only after a first context was imported).
2. **A character value set** (Step 2 checks `Text 150`).
Nothing else (VERIFIED).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect `ZIP written` and the 13 CSV files with 0 rows each when nobody has added a context yet (VERIFIED, 'Case A'); if an earlier run added one, the flexfield and its contexts are listed ('Case B'). In Case A the grep checks in this step print 0 because the files are empty. The context rows are in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv` and the segment rows of the contexts are in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv` (the file `..._CONTEXT_SEGMENT.csv` is something else and stays unchanged; VERIFIED). Check that CTX and SEG are not already used: `grep -c '<CTX>' "<RUN>/export_before/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv"`, and the same with `<SEG>` on the SEGMENT file, must print 0. COL is checked by the helper in Step 3 (it refuses a column used by a global segment).

## Step 2. Check the value set (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/valueSets --query onlyData=true --query "q=ValueSetCode='Text 150'" --query fields=ValueSetCode,ValueDataType --no-open-browser --output "<RUN>/vs.json" > "<RUN>/rest1.out" 2>&1
<PY> -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('value set found' if d['count'] else 'NOT FOUND: pick another character value set from the export segment rows')" "<RUN>/vs.json"
```
VERIFIED: `Text 150` exists (VARCHAR2).

## Step 3. Build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/dff_context_package.py" \
  --export-dir "<RUN>/export_before/unz" --dff PROJECTS_STD_COST_COLLECTION --parent-json "<RUN>/parent.json" --prefix "<PREFIX>" \
  --context <CTX> --segment <SEG> --column <COL> --value-set "<VS>" --enabled N \
  --out-dir "<RUN>/payload" --zip-name new.zip
```
Expect (VERIFIED) `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows` and the ZIP path (`<RUN>/payload/new.zip`). The context is disabled (`--enabled N`), so no screen shows it.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD --task-name "Manage Project Standard Cost Collection Flexfield: Grants Management" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv" ContextCode "<CTX>" "EnabledFlag=N"
```
PASS = `added 1` on the context file and on the segment file (and on the flexfield file when the before-export was empty), `removed 0, changed 0` everywhere, `RESULT: PASS`, `CHECK: PASS` (VERIFIED). If another person added a context to the same package between your two exports, extra `added` rows are normal; your own CTX must be there.

## Known blocker (VERIFIED, 2026-12-05)
- Try 1 ATTRIBUTE10: ProcessId 100004744544648, 0 rows processed, FND-2637 not a registered column, nothing created
- Try 2 ATTRIBUTE_CHAR2: ProcessId 100004744544743, 0 rows processed, FND-2637 not a registered column, nothing created
- Try 3 PJC_ATTRIBUTE1: ProcessId 100004744545583, 0 rows processed, FND-2637 not a registered column, nothing created
- `PROJECTS_STD_COST_COLLECTION` has no context in the export, and no column name is documented where we looked (REST describe shows only the context column). **Next step:** one person makes ONE context with ONE segment on the screen (Manage Project Standard Cost Collection Flexfield, Edit), runs Step 1, reads the segment's `ColumnName` in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv`, then runs Steps 3 to 5 with that COL and a NEW name. The same flexfield serves the 6 standard cost collection tasks.
- Steps 1 and 2 are VERIFIED; Steps 3 and 4 are VERIFIED up to Oracle's column check.

## Rules and limits
1. New contexts only; never send an existing context code. The flexfield row goes in unchanged (read from the export).
2. The test context stays (no delete); it is disabled and used on no page. A column is used only inside the context, but the helper refuses columns used by global segments.
3. This skill adds a context to flexfield `PROJECTS_STD_COST_COLLECTION`. Other tasks may share the flexfield or its export package (see the first paragraph); run their tests one after the other.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-05 (VERIFIED, one text segment).

## Worked example of the refused tries (2026-12-05)
| Step | Result |
|---|---|
| Export before | flexfield rows, contexts and segments as listed (counts depend on earlier work) |
| Refused record (not created) | context `GAPFILL_AB_PF20_S3` (disabled) with one text segment on `(none found)`, value set Text 150, flexfield `PROJECTS_STD_COST_COLLECTION` |
| Import | ProcessId 100004744544648: 3 rows processed, 0 failed; IMPORT: PASS |
| Export after | context and segment added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
