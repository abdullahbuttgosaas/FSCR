---
skill_id: "gosaas.gap-fills.project-financial-management.manage-milestones"
name: "Manage Milestones (GoSaaS gap fill)"
description: "Add ONE new code to the Requirement Milestone lookup type through FSCR's setup-task CSV export and import, then prove it with REST and a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 7 (AB), 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJT_MANAGE_MILESTONES"
task_name: "Manage Milestones"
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

# Manage Milestones (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
Milestones in Project Execution (for requirements) are the codes of the lookup type `PJT_REQMT_MILESTONE` (Requirement Milestone, extensible, VERIFIED). This skill adds ONE **new** code with your PREFIX. The type row is sent unchanged (REST copy) because a code row is processed only with its parent row in the same ZIP.
Do not use it to change, end-date or delete an existing record: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
CODE     = the new lookup code: PREFIX + short name, upper case letters, digits and _ (at most 30 characters; GUESS)
MEANING  = the code's display name, not used by another code of the type (at most 80 characters; GUESS)
DESC     = a short neutral description, e.g. GoSaaS gap fill test milestone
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
1. **The lookup type `PJT_REQMT_MILESTONE`** (VERIFIED: exists, `CustomizationLevel U` = users may add codes). Step 2 reads it live.
Nothing else (VERIFIED).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJT_MANAGE_MILESTONES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect `ZIP written` and these files (VERIFIED): `FND_APP_STANDARD_LOOKUP.csv`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv` (header only, 0 rows, when nobody has ever added a code by import; after a first import, by you or by an earlier run of this skill, the type file holds the type row and the code file lists **all** codes of the type, as in the 'Counts grow' note above).

## Step 2. Read the type and ALL its codes by REST (read only), then build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
P="/fscmRestApi/resources/11.13.18.05/standardLookups/PJT_REQMT_MILESTONE"
<PY> -B "$H" "<FSCR>" "$P" --query onlyData=true --no-open-browser --output "<RUN>/type_before.json" > "<RUN>/rest1.out" 2>&1; echo "rc=$?"
<PY> -B "$H" "<FSCR>" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_before.json" > "<RUN>/rest2.out" 2>&1; echo "rc=$?"
S="<GAPS>/project-financial-management/scripts"
TYPEROW=$(<PY> -I "$S/lookup_type_row.py" "<RUN>/type_before.json" --codes-json "<RUN>/codes_before.json" --kind standard --new-code <CODE> --new-meaning "<MEANING>") && \
<PY> -I "$S/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix "<PREFIX>" \
  --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode \
  --row "$TYPEROW" \
  --row "ORA_FND_APP_STANDARD_LOOKUP_CODE.csv|FND_APP_STANDARD_LOOKUP.LookupType=PJT_REQMT_MILESTONE|LookupCode=<CODE>|Meaning=<MEANING>|Description=<DESC>|EnabledFlag=Y"
```
- Both `rc=0` = the reads worked. Read the codes with `child/lookupCodes` and `limit=500`, never with `expand=lookupCodes` (only the first 25 codes).
- `lookup_type_row.py` copies the type row **unchanged** from REST and STOPS if the type is not extensible, the code list is incomplete, CODE exists or MEANING is used. The type row must be in the ZIP (VERIFIED).
- Expect `FND_APP_STANDARD_LOOKUP.csv: 1 row(s)`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv: 1 row(s)` and the ZIP path (VERIFIED). Leave dates, `DisplaySequence`, `Tag` and audit columns empty.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJT_MANAGE_MILESTONES --task-name "Manage Milestones" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Application Standard Lookup. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (type row + code row), `IMPORT: PASS`.

## Step 4. Read back (REST, then a second export)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
<PY> -B "$H" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJT_REQMT_MILESTONE/child/lookupCodes --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_after.json" > "<RUN>/rest3.out" 2>&1
<PY> -I -c "import json,sys; c=json.load(open(sys.argv[1]))['items']; print('codes', len(c)); [print(x['LookupCode'], '|', x['Meaning'], '|', x['EnabledFlag']) for x in c if x['LookupCode']==sys.argv[2]]" "<RUN>/codes_after.json" "<CODE>"
```
Then the second export and the compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJT_MANAGE_MILESTONES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/ORA_FND_APP_STANDARD_LOOKUP_CODE.csv" LookupCode "<CODE>" "EnabledFlag=Y"
```
PASS = REST prints your CODE with `Y`, the compare shows `added 1` on the code file and `added 0` on the type file (the type row is unchanged), `removed 0, changed 0`, `RESULT: PASS`, and `CHECK: PASS` (VERIFIED).

## Rules and limits
1. New codes only; never send an existing code. The type row goes in unchanged.
2. The test code stays (no delete). A new milestone code that no requirement uses changes nobody's work.
3. Tested on one environment, release 11.13.26.10.0, on 2026-12-05 (VERIFIED).

## Worked example (VERIFIED, 2026-12-05). Do not reuse this name.
| Step | Result |
|---|---|
| Export before | both CSV files header only (0 rows); REST: 0 codes (a later run already sees the earlier codes) |
| New record | `GAPFILL_AB_PF17_MS1` (Y) |
| Import | ProcessId 100004743575323: 2 rows processed, 0 failed; IMPORT: PASS |
| Read back | REST lists the code; export after: added 1 + 1, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
