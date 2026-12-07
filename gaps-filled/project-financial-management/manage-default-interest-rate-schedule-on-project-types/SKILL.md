---
skill_id: "gosaas.gap-fills.project-financial-management.manage-default-interest-rate-schedule-on-project-types"
name: "Manage Default Interest Rate Schedule on Project Types (GoSaaS gap fill)"
description: "Set the default capitalized interest rate schedule on ONE own capital project type through FSCR's setup-task CSV export and import (rows written in full), then prove it with a second export. Own test records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 10 (batch 20), 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_DEFAULT_INTEREST_RATE_SCHEDULE_ON_PROJECT_TYPES"
task_name: "Manage Default Interest Rate Schedule on Project Types"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that sets the schedule on one own capital project type. Plan as if it stays (this skill never deletes)."
---

# Manage Default Interest Rate Schedule on Project Types (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-07) · **GUESS** = judgment, not tested.

## What it is and when to use
Each capital project type can name a default capitalized interest rate schedule for its projects. This skill sets that schedule on **your own** capital test project type.
The export lists **every** project type (capital or not), one row each, with its default schedule (VERIFIED; the row count grows as types are added).
This task has no records of its own: every import **updates** a project type. So use it only on your **own** capital test type, made for this test (Prerequisites), never on a type someone else uses.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = your own capital project type (EnableCapitalizationFlag Y), made for this test
SCHED    = a capitalized interest rate schedule, your own test schedule (gap skill `manage-capitalized-interest-rate-schedules`)
```
NAME is an **existing** project type here: your own capital test type (made first with the gap skill `manage-project-types-capitalization-options`), never a type someone else uses. Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls. Use bash (in zsh an unquoted variable holding two words stays one argument).
- **Never read the import log or the export metadata XML with cat, sed or grep**, and never list `import_result` with `ls`: the log holds the environment name and the submitting user name, and FSCR's output file names start with the environment name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); Step 5 filters them out. Never paste them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- A call "hangs" when it has not returned after 10 minutes (output goes to a file; exports and imports wait up to 500 seconds by design).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_DEFAULT_INTEREST_RATE_SCHEDULE_ON_PROJECT_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **Your own capital project type** NAME (task Manage Project Types: Capitalization Options; VERIFIED: `FSCRT_AA_GF_PTI1`, a copy of the own capital type `FSCRT_AA_GF_PTC3`, made first with the gap skill `manage-project-types-capitalization-options`, ProcessId 100004743598835). A new capital type appears in this export at once (VERIFIED).
2. **A capitalized interest rate schedule** SCHED (VERIFIED: the own schedule `FSCRT_AA_GF_CIS1`, gap skill `manage-capitalized-interest-rate-schedules`).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_DEFAULT_INTEREST_RATE_SCHEDULE_ON_PROJECT_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'listed (ok)' if sys.argv[3] in c else 'NOT listed: STOP')" "<RUN>/export_before/unz/PJF_PROJ_TYPE_CAP_INT_RATE_SCH.csv" ProjectType "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJF_PROJ_TYPE_CAP_INT_RATE_SCH.csv` (ProjectType, RateSchName). NAME must be `listed (ok)` (it exists). The export lists **every** project type, one row each, RateSchName empty unless set (VERIFIED: 17 rows in our test, 19 in a later run; other test types may already have a schedule). Being listed does **not** prove NAME is a capital type: Step 2 checks that.

## Step 2. Check the schedule (read only)
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code PJC_MANAGE_CAPITALIZED_INTEREST_RATE_SCHEDULES --data --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/cis" > "<RUN>/cis.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/cis"
<PY> -I -c "import sys,csv; c=[r['RateSchName'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('SCHED', 'exists' if sys.argv[2] in c else 'MISSING: STOP')" "<RUN>/cis/unz/PJC_CAPINT_RATE_SCHEDULE.csv" "<SCHED>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES --data --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/capopt" > "<RUN>/capopt.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/capopt"
<PY> -I -c "import sys,csv; [print('NAME capital:', r['EnableCapitalizationFlag']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['ProjectType']==sys.argv[2]]" "<RUN>/capopt/unz/PJF_PROJECT_TYPE.csv" "<NAME>"
<PY> -I -c "import sys,csv; [print('NAME schedule now:', r['RateSchName'] or '(empty)') for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['ProjectType']==sys.argv[2]]" "<RUN>/export_before/unz/PJF_PROJ_TYPE_CAP_INT_RATE_SCH.csv" "<NAME>"
```
`SCHED exists`, `NAME capital: Y` and `NAME schedule now: (empty)` (VERIFIED). `NAME capital: N` = not a capital type: STOP (GUESS: Oracle may refuse a schedule on it; not tried). If NAME already has a schedule, it is not a fresh test type: make a new one.

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --only \
  --edit-row "PJF_PROJ_TYPE_CAP_INT_RATE_SCH.csv|ProjectType=<NAME>|RateSchName=<SCHED>"
```
Expect `PJF_PROJ_TYPE_CAP_INT_RATE_SCH.csv: 1 row(s)` and the ZIP path (VERIFIED). The package holds only NAME's row (copied from the export, RateSchName changed); the metadata XML is copied unchanged. These export files have no audit columns (VERIFIED). `--edit-row` copies the ONE export row of NAME and changes only RateSchName; `--only` writes only that file (VERIFIED).

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_DEFAULT_INTEREST_RATE_SCHEDULE_ON_PROJECT_TYPES --task-name "Manage Default Interest Rate Schedule on Project Types" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Type Default Capitalized Interest Rate Schedule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row changes nothing (GUESS here, VERIFIED for other tasks), so fix the cause and import the same row again.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed. Here the compare shows `changed 1` with NAME as the only changed key and therefore prints `RESULT: FAIL` (the helper counts every change as FAIL); that is the expected result.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_DEFAULT_INTEREST_RATE_SCHEDULE_ON_PROJECT_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_PROJ_TYPE_CAP_INT_RATE_SCH.csv=ProjectType | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_PROJ_TYPE_CAP_INT_RATE_SCH.csv" ProjectType "<NAME>" "RateSchName=<SCHED>"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem; VERIFIED).
PASS = the file shows `added 0, removed 0, changed 1`, the only changed key is NAME (`removed/changed: <NAME>`; `RESULT: FAIL` is expected, see above), and each `row_check.py` run prints the row count, `(ok)` on every column line it checks (a run without columns prints none) and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. Change only your own test type; never send another type's row and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). The own test type has no projects, so its default schedule changes nobody's interest.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-07 (VERIFIED).

## Worked example (VERIFIED, 2026-12-07). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV file above; NAME listed, its schedule empty |
| Changed own record | `FSCRT_AA_GF_PTI1`, schedule set to FSCRT_AA_GF_CIS1 (was empty) |
| Import | ProcessId 100004744569318: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | added 0, removed 0, changed 1 (only `FSCRT_AA_GF_PTI1`); no other type changed; CHECK: PASS |
