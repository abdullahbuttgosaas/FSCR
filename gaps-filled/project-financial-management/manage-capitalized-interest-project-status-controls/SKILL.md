---
skill_id: "gosaas.gap-fills.project-financial-management.manage-capitalized-interest-project-status-controls"
name: "Manage Capitalized Interest Project Status Controls (GoSaaS gap fill)"
description: "Add ONE new project status through FSCR's setup-task CSV export and import (round-trip copy of a working record), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 10 (batch 19), 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_CAPITALIZED_INTEREST_PROJECT_STATUS_CONTROLS"
task_name: "Manage Capitalized Interest Project Status Controls"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new project status. Plan as if it stays (this skill never deletes)."
---

# Manage Capitalized Interest Project Status Controls (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-07) · **GUESS** = judgment, not tested.

## What it is and when to use
Project status controls say what may happen to a project in a given status. This task sets the capitalized interest control (`CAPITALIZED_INTEREST`: may capitalized interest be calculated for a project in this status). This skill adds a **new** user project status, a copy of an existing user status, with `CAPITALIZED_INTEREST` enabled.
The export lists **every** project status (predefined and user statuses) with all its controls. The tasks Manage Asset Capitalization, Burden Transaction and Capitalized Interest Project Status Controls export the **same** files and rows (VERIFIED): run their tests one after the other.
Use this skill to add a **new** project status. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new project status name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test project status"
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
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_CAPITALIZED_INTEREST_PROJECT_STATUS_CONTROLS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
None to create: SOURCE is an existing user status (VERIFIED). The copy is not a starting status (StartingStatusFlag N) and no next-allowable list names it, so no project moves into it unless someone adds it to a list (GUESS: not tried). Never copy a predefined status with PredefinedFlag Y (GUESS: Oracle may refuse it; not tried).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_CAPITALIZED_INTEREST_PROJECT_STATUS_CONTROLS --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/PJF_PROJECT_STATUSES.csv" ProjectStatusName "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJF_PROJECT_STATUSES.csv` (ProjectStatusName, StatusType, ProjectSystemStatusCode, Description, PredefinedFlag, StartingStatusFlag, NextAllowableStatusFlag, dates, Attribute*), `PJF_STATUS_LIST.csv` (the same status again, same key), `PJF_STATUS_LIST_TRANSLATION.csv`, `PJF_PROJECT_STATUS_CONTROLS.csv` (one row per status and control: ActionCode, EnabledFlag, AllowOverridesFlag, SortOrder) and `PJF_NEXT_ALLOW_STATUSES.csv` (next allowable statuses). If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Choose SOURCE (read only)
SOURCE = a **user** project status (PredefinedFlag N) of system status `DRAFT`, not a test record of an earlier run (prefer a name that does not start with a test prefix such as `FSCRT_`; VERIFIED: `Suspended`). The new status copies SOURCE's rows in `PJF_PROJECT_STATUSES.csv` and `PJF_STATUS_LIST.csv`, its translation and **all** its control rows (7 in our test), with PredefinedFlag N, StartingStatusFlag N, and the control `CAPITALIZED_INTEREST` (calculate capitalized interest) enabled (EnabledFlag Y); every other control keeps SOURCE's value. The second command lists SOURCE's controls (control, ActionCode, EnabledFlag); `CAPITALIZED_INTEREST` must be among them.
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv; cols=sys.argv[2].split(); [print(' | '.join(r.get(c,'') for c in cols)) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/PJF_PROJECT_STATUSES.csv" "ProjectStatusName ProjectSystemStatusCode PredefinedFlag StartingStatusFlag"
<PY> -I -c "import sys,csv; [print('control', r['ActionCode'], r['EnabledFlag']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['PJF_STATUS_LIST.ProjectStatusName']==sys.argv[2]]" "<RUN>/export_before/unz/PJF_PROJECT_STATUS_CONTROLS.csv" "<SOURCE>"
```
The first command prints one line per record (ProjectStatusName, ProjectSystemStatusCode, PredefinedFlag, StartingStatusFlag); the second command lists the controls of SOURCE (control, ActionCode, EnabledFlag). Pick SOURCE by the rule in this step.

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_multi_top.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --top PJF_PROJECT_STATUSES.csv --top PJF_STATUS_LIST.csv --key ProjectStatusName --source "<SOURCE>" --new "<NAME>" \
  --set "*:PredefinedFlag=N" --set "PJF_PROJECT_STATUSES.csv:Description=<DESC>" --set "PJF_STATUS_LIST.csv:Description=<DESC>" \
  --set "PJF_STATUS_LIST_TRANSLATION.csv:Description=<DESC>" \
  --set "PJF_PROJECT_STATUSES.csv:StartingStatusFlag=N" --set "PJF_STATUS_LIST.csv:StartingStatusFlag=N" \
  --set-where "PJF_PROJECT_STATUS_CONTROLS.csv:ActionCode=CAPITALIZED_INTEREST:EnabledFlag=Y"
```
Expect `PJF_NEXT_ALLOW_STATUSES.csv: 0 row(s)`, `PJF_PROJECT_STATUSES.csv: 1 row(s)`, `PJF_PROJECT_STATUS_CONTROLS.csv: 7 row(s)` (one per control of SOURCE), `PJF_STATUS_LIST.csv: 1 row(s)`, `PJF_STATUS_LIST_TRANSLATION.csv: 1 row(s)` and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged. These export files have no audit columns (VERIFIED). The builder (made for packages with two top files that share one key) copies SOURCE's row in both top files and every child row whose `PJF_PROJECT_STATUSES.ProjectStatusName` / `PJF_STATUS_LIST.ProjectStatusName` columns equal SOURCE, puts NAME there, clears the audit columns, applies the `--set` values (`--set-where` changes EnabledFlag only on the `CAPITALIZED_INTEREST` control row), and refuses a NAME without PREFIX, longer than 30, or already in a top file. SOURCE's next-allowable rows are not copied (they belong to other statuses), so `PJF_NEXT_ALLOW_STATUSES.csv` gets 0 rows (VERIFIED).

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_CAPITALIZED_INTEREST_PROJECT_STATUS_CONTROLS --task-name "Manage Capitalized Interest Project Status Controls" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Next Allowable Status. Status: Completed successfully`, `Business object: Project Status. Status: Completed successfully`, `Business object: Project Status Control. Status: Completed successfully`, `Business object: Project Status List. Status: Completed successfully`, `Total Objects Processed: 4`, `Total Objects Succeeded: 4` (one `A total of 1 rows were processed` line; VERIFIED), `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_CAPITALIZED_INTEREST_PROJECT_STATUS_CONTROLS --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_PROJECT_STATUSES.csv=ProjectStatusName | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_PROJECT_STATUSES.csv" ProjectStatusName "<NAME>" "PredefinedFlag=N" "StartingStatusFlag=N"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_PROJECT_STATUS_CONTROLS.csv" PJF_STATUS_LIST.ProjectStatusName "<NAME>"
<PY> -I -c "import sys,csv; [print('control', r['ActionCode'], r['EnabledFlag']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['PJF_STATUS_LIST.ProjectStatusName']==sys.argv[2]]" "<RUN>/export_after/unz/PJF_PROJECT_STATUS_CONTROLS.csv" "<NAME>"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem; VERIFIED).
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run prints the row count, `(ok)` on every column line it checks (a run without columns prints none) and ends with `CHECK: PASS`; the last command lists the 7 controls of NAME with `CAPITALIZED_INTEREST Y` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new project status that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-07 (VERIFIED).

## Worked example (VERIFIED, 2026-12-07). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| SOURCE | `Suspended` (user status, system status DRAFT, 7 controls) |
| New record | `FSCRT_AA_GF_STC1`, PredefinedFlag N, StartingStatusFlag N, 7 controls, `CAPITALIZED_INTEREST` Y, the others as SOURCE (all N) |
| Import | ProcessId 100004744568766: 4 objects processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
