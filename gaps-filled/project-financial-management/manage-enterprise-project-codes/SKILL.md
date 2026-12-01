---
skill_id: "gosaas.gap-fills.project-financial-management.manage-enterprise-project-codes"
name: "Manage Enterprise Project Codes (GoSaaS gap fill)"
description: "Create ONE new, disabled enterprise project code (a free TEXT slot, with its US translation row) through FSCR's setup-task CSV export and import, then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 06, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJT_MANAGE_ENTERPRISE_PROJECT_CODES"
task_name: "Manage Enterprise Project Codes"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports; one CSV import that creates one new, disabled enterprise project code in a free slot. Plan as if it stays (this skill never deletes)."
---

# Manage Enterprise Project Codes (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
Enterprise project codes are extra fields that every project gets (for example a city or a product family). Oracle gives a fixed set of **slots** (columns such as `TEXT_ATTR01` or `TASK_CODE01_ID` on table `PJF_PROJ_ELEMENTS_B`); defining a code puts a header text on one free slot. Each code is one row of `PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE` (key = `ColumnName` + `ProjectId` + `TableName`) with a data type, header text, description, enabled flag, global flag and object type, plus a translation row; LOV codes also have value rows in `PJT_PROJECT_TASK_ENTERPRISE_CODE` (VERIFIED file layout).
`ObjectType=PJF_STRUCTURES` makes it a project code (VERIFIED: the import log names the business object `Project Code`). Project codes and task codes share **one package and one list of slots**: task Manage Enterprise Task Codes exports the same files and rows (VERIFIED), so a slot used by either is taken.
This skill creates ONE **new**, **disabled** (`EnabledFlag=N`) TEXT code on a free slot, so no page shows it (GUESS for the page effect). Do not use it to change an existing code: a row with a used slot would update it. Slots are limited and the code cannot be deleted by CSV: the test uses one slot for good (GUESS: a person can delete an unused code on the page).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder that holds project-financial-management\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME   = the new header text (ColumnHeaderText): PREFIX + short name, upper case letters, digits, _ (e.g. GAPFILL_AB_X1). GUESS max 30 characters
DESC   = a description. Default: "GoSaaS gap fill test". Must not contain | or =
SLOT   = a free TEXT slot: TEXT_ATTR + 2 digits, the lowest number NOT in the export's ColumnName column (VERIFIED slots: TEXT_ATTR01, TEXT_ATTR02, TEXT_ATTR03). GUESS: Oracle has more TEXT slots (TEXT_ATTR04 and up); a slot number that does not exist is refused at the import
LANG   = the language of the translation row. Use US (VERIFIED); GUESS: use your base language if it is not US
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example.
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables at the top of the same block and use `"$NAME"`).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export and import file names start with the environment name; never copy them into reports. Never open the metadata XML in a report: it holds a user name.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder (read-only; up to 3 times) and use that folder from then on. VERIFIED (it happened once in our test of this module).
- **Network drop during the import:** if `import.out` shows `Error: Failed calling ...` and **no** ProcessId line, do not import again at once: wait 10 minutes, then run a new export; if NAME is not in it, nothing was created and you may try once more with a NEW name. If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJT_MANAGE_ENTERPRISE_PROJECT_CODES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None. The code stands alone (global: `ProjectId` empty, `GlobalFlag=Y`). Step 1 shows which slots are taken. VERIFIED

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJT_MANAGE_ENTERPRISE_PROJECT_CODES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 5 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv` (9 columns: `ColumnName`, `ProjectId`, `TableName`, `AttrDataType`, `ColumnHeaderText`, `Description`, `EnabledFlag`, `GlobalFlag`, `ObjectType`), `PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE_TRANSLATION.csv` (7 columns: the 3 parent key columns, `ColumnHeaderText`, `Description`, `Language`, `SourceLang`), `PJT_PROJECT_TASK_ENTERPRISE_CODE.csv` and `PJT_PROJECT_TASK_ENTERPRISE_CODE_TRANSLATION.csv` (LOV values). The export lists every enterprise code of both kinds (VERIFIED: 3 codes before our test, slots used: TEXT_ATTR01 (a project code), TASK_CODE01_ID, TASK_CODE02_ID).
List the used slots and pick SLOT:
```bash
python -I -c "import sys,csv; u=sorted(r['ColumnName'] for r in csv.DictReader(open(sys.argv[1]+'/PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv',encoding='utf-8-sig'))); print('used:', u); print('free TEXT slot:', next('TEXT_ATTR%02d'%i for i in range(1,100) if 'TEXT_ATTR%02d'%i not in u))" "<RUN>/export_before/unz"
```
Also check that NAME is not already a `ColumnHeaderText`.
REST: no REST resource for enterprise codes was found (`enterpriseProjectCodes`, `projectEnterpriseCodes`: HTTP 404, VERIFIED), so the export compare in Step 4 is the read-back.

## Step 2. Build the package (new record only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv=ColumnHeaderText --new PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv=ColumnName \
  --row "PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv|ColumnName=<SLOT>|TableName=PJF_PROJ_ELEMENTS_B|AttrDataType=TEXT|ColumnHeaderText=<NAME>|Description=<DESC>|EnabledFlag=N|GlobalFlag=Y|ObjectType=PJF_STRUCTURES" \
  --row "PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE_TRANSLATION.csv|PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.ColumnName=<SLOT>|PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.TableName=PJF_PROJ_ELEMENTS_B|ColumnHeaderText=<NAME>|Description=<DESC>|Language=<LANG>|SourceLang=<LANG>"
```
- Expect `PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv: 1 row(s)`, `PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE_TRANSLATION.csv: 1 row(s)`, `0 row(s)` for the 2 LOV value files, and the ZIP path. VERIFIED. The builder refuses a NAME without PREFIX, a NAME already used, and a SLOT already in the export (`--new`).
- Leave `ProjectId` empty (a global code) in both rows. VERIFIED
- `AttrDataType` must match the slot family: TEXT for `TEXT_ATTRnn` (VERIFIED). GUESS: LOV codes use `TASK_CODEnn_ID` slots and need value rows; not tested.
- Keep `EnabledFlag=N` in a test. VERIFIED

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJT_MANAGE_ENTERPRISE_PROJECT_CODES --task-name "Manage Enterprise Project Codes" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Business object: Project Code. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed` (the log counts only the top object; Step 4 proves the translation row), `IMPORT: PASS`.
- `Completed with errors` and `1 rows of them failed` = nothing was created; read the `JBO-` line (JBO-27014 names a required column), fix one thing, and use a NEW name for the next try.

## Step 4. Read back (second export + compare)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJT_MANAGE_ENTERPRISE_PROJECT_CODES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv=ColumnName --key PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE_TRANSLATION.csv=PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.ColumnName \
  --expect PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE.csv=<SLOT> --expect PJT_PROJECT_MANAGEMENT_ENTERPRISE_PROJECT_CODE_TRANSLATION.csv=<SLOT>
```
`RESULT: PASS` = your code (key SLOT) and its translation row were added, nothing removed, no existing row changed (the LOV value files show added 0). VERIFIED. If the export prints `NO ZIP`, export again into a new folder (for example `export_after2`) and use that folder in the compare; a compare that says there is no export in a folder means "export again", not "the import failed".

## Rules and limits
1. New records only; never import a full export and never send an existing slot.
2. Keep all files of the export in the package (the builder writes the files you send no rows to with their header only); the metadata XML unchanged.
3. Test records stay (no delete). The code stays disabled.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 3 codes (TEXT_ATTR01 (a project code), TASK_CODE01_ID, TASK_CODE02_ID), 3 translations, 5 LOV values |
| New record | slot `TEXT_ATTR02`, header `GAPFILL_AB_PF6_EP1`, TEXT, disabled, global, ObjectType PJF_STRUCTURES, translation US |
| Import | ProcessId 100004743527423: business object Project Code, 1 row processed, 0 failed |
| Export after + compare | 3 -> 4 in both code files; added `TEXT_ATTR02` (1 + 1), removed 0, changed 0: RESULT PASS |
