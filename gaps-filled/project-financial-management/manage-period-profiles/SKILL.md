---
skill_id: "gosaas.gap-fills.project-financial-management.manage-period-profiles"
name: "Manage Period Profiles (GoSaaS gap fill)"
description: "Add ONE new period profile through FSCR's setup-task CSV export and import (round-trip copy of a working record), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 6 (batch 11), 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJO_MANAGE_PERIOD_PROFILES"
task_name: "Manage Period Profiles"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new period profile. Plan as if it stays (this skill never deletes)."
---

# Manage Period Profiles (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
A period profile defines how periods are grouped in the project financial plan views (based on the accounting calendar, `TimePhaseCode G`, or the project accounting calendar, `P`). This skill adds a **new** period profile by copying a predefined one (round trip) with `PreDefinedFlag = N`.
The export lists the two predefined profiles `Accounting Period` and `Project Accounting Period` plus any profiles made later (VERIFIED).
Use this skill to add a **new** period profile. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new period profile name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test period profile"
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
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJO_MANAGE_PERIOD_PROFILES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test (audit columns empty were accepted).

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
None: a period profile is stand-alone. Never change the predefined profiles: the copy gets a new name and `PreDefinedFlag = N` (VERIFIED).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJO_MANAGE_PERIOD_PROFILES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/PJO_PERIOD_PROFILE.csv" Name "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJO_PERIOD_PROFILE.csv` (Name, Description, PreDefinedFlag, StartDate, TimePhaseCode ...), `PJO_PERIOD_PROFILE_DETAIL.csv` (the period buckets: FromAnchorPosition, AnchorPeriodFlag, NumOfPeriods) and `PJO_PERIOD_PROFILE_TRANSLATION.csv`. If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Choose SOURCE (read only)
SOURCE = `Accounting Period` (TimePhaseCode G) or `Project Accounting Period` (P). Both are predefined and should exist in every environment (VERIFIED here; GUESS elsewhere). The copy keeps all its detail rows (period buckets).
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv; cols=sys.argv[2].split(); [print(' | '.join(r.get(c,'') for c in cols)) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/PJO_PERIOD_PROFILE.csv" "Name PreDefinedFlag TimePhaseCode StartDate"
```
The command prints one line per record (Name, PreDefinedFlag, TimePhaseCode, StartDate); pick SOURCE by the rule above.

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --top PJO_PERIOD_PROFILE.csv --key Name --source "<SOURCE>" --new "<NAME>" --max-len 30 \
  --set "PJO_PERIOD_PROFILE.csv:PreDefinedFlag=N" \
  --set "PJO_PERIOD_PROFILE.csv:StartDate=<START>" \
  --set "*:Description=<DESC>"
```
Expect `PJO_PERIOD_PROFILE.csv: 1 row(s)`, `PJO_PERIOD_PROFILE_DETAIL.csv: <n> row(s)` (54 for `Accounting Period`, VERIFIED) and `PJO_PERIOD_PROFILE_TRANSLATION.csv: 1 row(s)` and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged and the audit columns are left empty (VERIFIED: Oracle accepts them empty). The builder copies SOURCE's top row and every child row that points to it, puts NAME in the key columns, applies the `--set` values, and refuses a NAME without PREFIX, longer than 30, or already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJO_MANAGE_PERIOD_PROFILES --task-name "Manage Period Profiles" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Period Profile. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Project Period Profile Detail. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJO_MANAGE_PERIOD_PROFILES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJO_PERIOD_PROFILE.csv=Name | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJO_PERIOD_PROFILE.csv" Name "<NAME>" "PreDefinedFlag=N"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJO_PERIOD_PROFILE_DETAIL.csv" PJO_PERIOD_PROFILE.Name "<NAME>"
```
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run shows `(ok)` on every column line and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new period profile that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-03 (VERIFIED).

## Worked example (VERIFIED, 2026-12-03). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| SOURCE | `Accounting Period` |
| New record | `FSCRT_AA_GF_PP1` |
| Import | ProcessId 100004744519491: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
