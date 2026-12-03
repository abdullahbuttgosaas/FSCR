---
skill_id: "gosaas.gap-fills.project-financial-management.manage-expenditure-types-proceeds-of-sale"
name: "Manage Expenditure Types: Proceeds of Sale Indicator (GoSaaS gap fill)"
description: "Add ONE new expenditure type through FSCR's setup-task CSV export and import (round-trip copy of a working record), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 6 (batch 12), 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_PROCEEDS_OF_SALE_INDICATOR_ON_EXPENDITURE_TYPES"
task_name: "Manage Expenditure Types: Proceeds of Sale Indicator"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new expenditure type. Plan as if it stays (this skill never deletes)."
---

# Manage Expenditure Types: Proceeds of Sale Indicator (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
This task sets an expenditure type's **Proceeds of Sale** indicator (`ProceedsFlag`), used to track proceeds of sale of capital assets. This skill adds a **new** expenditure type with `ProceedsFlag = Y` by copying a working expenditure type (round trip) under a new name. See also `../manage-expenditure-types/SKILL.md` (same package, same method).
The export is the same as Manage Expenditure Types: it lists every expenditure type (VERIFIED).
Use this skill to add a **new** expenditure type. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new expenditure type name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test expenditure type"
START    = a start date in the export's format, e.g. 2026/01/01
SOURCE   = the name of a working record of the export to copy (Step 2)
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
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_PROCEEDS_OF_SALE_INDICATOR_ON_EXPENDITURE_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test (audit columns empty were accepted).

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **A working expenditure type** to copy (SOURCE). The copy keeps SOURCE's expenditure category, revenue category, unit of measure and classes (VERIFIED).
Nothing else (VERIFIED).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_PROCEEDS_OF_SALE_INDICATOR_ON_EXPENDITURE_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/PJF_PROJECT_EXPENDITURE_TYPE.csv" ExpenditureTypeName "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJF_PROJECT_EXPENDITURE_TYPE.csv` (ExpenditureTypeName, RevenueCategoryCode, UnitOfMeasure1, StartDateActive, ProceedsFlag, ExpenditureCategoryName ...), `PJF_EXPENDITURE_TYPE_LINKAGE.csv` (expenditure type classes), `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv` (set assignments), `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv` and `PJF_EXPENDITURE_TYPE_BU.csv` (tax per business unit). If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Choose SOURCE (read only)
SOURCE = an expenditure type that has a set assignment row with SetCode COMMON and at least one linkage row (VERIFIED with `Professional`: linkages OT and ST). Never copy a SOURCE whose name or description holds a customer or person name into a report.
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv; cols=sys.argv[2].split(); [print(' | '.join(r.get(c,'') for c in cols)) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/PJF_PROJECT_EXPENDITURE_TYPE.csv" "ExpenditureTypeName ExpenditureCategoryName ProceedsFlag StartDateActive"
<PY> -I -c "import sys,csv,os; d=sys.argv[1]; k='PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName'; st={r[k] for r in csv.DictReader(open(os.path.join(d,'PJF_PROJECT_EXPENDITURE_TYPE_ST.csv'),encoding='utf-8-sig')) if r['SetCode']=='COMMON'}; ln={}; [ln.setdefault(r[k],[]).append(r.get('SystemLinkageFunction','')) for r in csv.DictReader(open(os.path.join(d,'PJF_EXPENDITURE_TYPE_LINKAGE.csv'),encoding='utf-8-sig'))]; [print(n, '| COMMON set:', 'yes' if n in st else 'no', '| linkages:', ' '.join(ln.get(n,[])) or 'none') for n in sorted(st|set(ln))]" "<RUN>/export_before/unz"
```
The first command prints one line per record (ExpenditureTypeName, ExpenditureCategoryName, ProceedsFlag, StartDateActive); the second prints, per expenditure type, whether it has a COMMON set row and which linkages (classes) it has (the child CSVs key on the column `PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName`). Pick SOURCE by the rule above.

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --top PJF_PROJECT_EXPENDITURE_TYPE.csv --key ExpenditureTypeName --source "<SOURCE>" --new "<NAME>" --max-len 30 \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:ProceedsFlag=Y" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:Description=<DESC>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv:Description=<DESC>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:StartDateActive=<START>" \
  --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:StartDateActive=<START>" \
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:EndDateActive=" \
  --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:EndDateActive=" \
  --keep-rows "PJF_PROJECT_EXPENDITURE_TYPE_ST.csv:SetCode=COMMON"
```
Expect `PJF_PROJECT_EXPENDITURE_TYPE.csv: 1 row(s)`, `PJF_EXPENDITURE_TYPE_LINKAGE.csv: <n> row(s)`, `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv: 1 row(s)`, `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv: 1 row(s)` and `PJF_EXPENDITURE_TYPE_BU.csv: 0 row(s)` (or SOURCE's tax rows). If `_ST.csv` shows 0 rows, SOURCE has no COMMON set: pick another SOURCE and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged and the audit columns are left empty (VERIFIED: Oracle accepts them empty). The builder copies SOURCE's top row and every child row that points to it, puts NAME in the key columns, applies the `--set` values, and refuses a NAME without PREFIX, longer than 30, or already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_PROCEEDS_OF_SALE_INDICATOR_ON_EXPENDITURE_TYPES --task-name "Manage Expenditure Types: Proceeds of Sale Indicator" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Expenditure Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_PROCEEDS_OF_SALE_INDICATOR_ON_EXPENDITURE_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_PROJECT_EXPENDITURE_TYPE.csv=ExpenditureTypeName | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_PROJECT_EXPENDITURE_TYPE.csv" ExpenditureTypeName "<NAME>" "ProceedsFlag=Y"
```
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run shows `(ok)` on every column line and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new expenditure type that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-03 (VERIFIED).

## Worked example (VERIFIED, 2026-12-03). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| SOURCE | `Professional` |
| New record | `FSCRT_AA_GF_ETP1` |
| Import | ProcessId 100004744519511: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
