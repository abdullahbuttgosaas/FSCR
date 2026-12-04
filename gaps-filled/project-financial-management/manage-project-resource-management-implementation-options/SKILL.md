---
skill_id: "gosaas.gap-fills.project-financial-management.manage-project-resource-management-implementation-options"
name: "Manage Project Resource Management Implementation Options (GoSaaS gap fill)"
description: "Test-and-restore ONE column of the one enterprise-wide row of Manage Project Resource Management Implementation Options through FSCR's setup-task CSV export and import, and prove the old value is back with a before/after export compare. There is no new record to create. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 23, 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJR_MANAGE_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTIONS"
task_name: "Manage Project Resource Management Implementation Options"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; two CSV imports that change ONE column of the existing row and put it back about two minutes later. The value differs from the original for those minutes."
---

# Manage Project Resource Management Implementation Options (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains the enterprise-wide implementation options of Project Resource Management (resource requests, assignments, utilisation and availability defaults). There is exactly ONE row for the enterprise. (VERIFIED: the export holds the one row).
The task creates no new record, so a test is a **test-and-restore**: change one column, prove the change by export, put the old value back, prove by a second export that the whole row is as before. Use it to show the CSV route works. To change the option for real, send the new value in Step 2 and skip Steps 3 to 5.
Other people's work reads these options: do it on a test environment and do not stop between the two imports.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS = the gaps-filled folder that holds project-financial-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
FILE = PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv
KEY  = EnterpriseId   (the column that identifies the row; read its value from the export: KEYVALUE)
COL  = ProjResourceReqCancelFlag   (the column that is changed and restored)
NEWV = the test value for COL. VERIFIED value: N (the export showed Y before). Another valid value of the same column also works; an invalid one is refused and nothing changes. It must differ from the value in your export.
OLDV = the value of COL in YOUR before-export (read it in Step 1)
```
In the commands below replace every `<...>` with its value (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`) and quote every path. Shell variables do not survive between tool calls.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_change"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`. FSCR's file names start with the environment name; never copy them into reports. Never open the metadata XML in a report.
- If an export makes no ZIP (`NO ZIP`), run it again into a NEW folder (read only, up to 3 times).
- If an import drops its connection with no ProcessId line: wait 2 minutes, export, and look at the column before doing anything else. If it printed a ProcessId the import still runs: never send it again.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- On HTTP 401/403 or a call that hangs with no output, stop and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in in the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None. The row exists already (VERIFIED). If your export shows **no** row, STOP: the skill does not apply (it would have to create the one enterprise row, which cannot be deleted).

## Step 1. Read-only export (the "before" state)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJR_MANAGE_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
python -I -c "import sys,csv; r=list(csv.reader(open(sys.argv[1]+'/'+sys.argv[2],encoding='utf-8-sig'))); h=r[0]; print({c:r[1][h.index(c)] for c in sys.argv[3:]})" "<RUN>/export_before/unz" PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv EnterpriseId ProjResourceReqCancelFlag
```
Expect `PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv` with 1 row (VERIFIED). The last command prints KEYVALUE and OLDV. Keep this export: it is the proof of the original state.

## Step 2. Change ONE column and import
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
S="<GAPS>/project-financial-management/scripts"
python -I "$S/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/change.zip" --prefix X \
  --edit-row "PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv|EnterpriseId=<KEYVALUE>|ProjResourceReqCancelFlag=<NEWV>"
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJR_MANAGE_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTIONS --task-name "Manage Project Resource Management Implementation Options" \
  --zip-file "<RUN>/payload/change.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_change" > "<RUN>/import_change.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import_change.out"
python -I "$S/read_import_log.py" "<RUN>/import_change"
```
- `--edit-row` copies the one export row, changes only COL, empties the audit columns and prints `COL 'old' -> 'new'` (VERIFIED). `--prefix X` is only a placeholder here: no new key is made.
- Success: `Status: Completed successfully`, `1 rows were processed. 0 rows of them failed`, `IMPORT: PASS` (VERIFIED). Keep the ProcessId.
- If the import fails nothing changed: read the reason, fix one thing, try again (no restore needed; confirm by export).

## Step 3. Prove the change (export "mid")
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJR_MANAGE_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_mid" > "<RUN>/export_mid.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_mid"
python -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_mid/unz" --key "PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv=EnterpriseId"
```
Expect `changed 1` on `PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv` and `RESULT: FAIL` (VERIFIED: FAIL is right here, because the compare counts any change as a failure). `changed 0` means the change did not reach Oracle: do not restore, go back to Step 2.

## Step 4. Restore the old value
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
S="<GAPS>/project-financial-management/scripts"
python -I "$S/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/restore.zip" --prefix X \
  --edit-row "PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv|EnterpriseId=<KEYVALUE>|ProjResourceReqCancelFlag=<OLDV>"
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJR_MANAGE_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTIONS --task-name "Manage Project Resource Management Implementation Options" \
  --zip-file "<RUN>/payload/restore.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_restore" > "<RUN>/import_restore.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import_restore.out"
python -I "$S/read_import_log.py" "<RUN>/import_restore"
```
The build line prints `COL 'x' -> 'OLDV'` where x is the value from the before-export (the builder prints the original, not the live value, VERIFIED): check the second value is OLDV. Do this at once, in the same sitting. If the restore fails, retry until it passes; never leave the test value in place.

## Step 5. Read back (export "after" + compare with "before")
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJR_MANAGE_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key "PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv=EnterpriseId"
```
`RESULT: PASS` with `changed 0` on every file = the old state is back (VERIFIED). That is the proof.

## Rules and limits
1. One row, one column at a time; never send other columns changed.
2. Always restore in the same sitting and prove it with Step 5.
3. Never create a second row; this task has no new records.
4. Release 11.13.26.10.0, one environment. Other columns were not tested (GUESS: they work the same way if the value is valid).

## Worked example (VERIFIED, 2026-12-05). Do not reuse as proof for your run.
| Step | Result |
|---|---|
| Export before | `PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv` 1 row; `ProjResourceReqCancelFlag` = `Y` |
| Change | `ProjResourceReqCancelFlag` -> `N`; 1 row processed, 0 failed |
| Export mid | changed 1 |
| Restore | `ProjResourceReqCancelFlag` -> `Y`; 1 row processed, 0 failed |
| Export after + compare | RESULT PASS, changed 0 |
