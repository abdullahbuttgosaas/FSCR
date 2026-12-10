---
skill_id: "gosaas.gap-fills.project-financial-management.manage-institutions"
name: "Manage Institutions (GoSaaS gap fill)"
description: "Add ONE new grants institution through FSCR's setup-task CSV export and import (rows written in full, with an HR location read live by REST), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 11 (batch 22), 2026-12-08. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_GMS_MANAGE_INSTITUTIONS"
task_name: "Manage Institutions"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new grants institution. Plan as if it stays (this skill never deletes)."
---

# Manage Institutions (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-08) · **GUESS** = judgment, not tested.

## What it is and when to use
Institutions (Grants Management) are the organizations that receive or administer awards; each has at least one **primary location** (an HR location) and may have contacts, audits, certifications and references. This skill adds a **new** institution with one primary location (award and billing location), written in full.
The export lists every institution with all its child records (VERIFIED: on our environment it held 0 rows before the first test).
Use this skill to add a **new** grants institution. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new grants institution name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test institution"
START    = a start date in the export's format (YYYY/MM/DD), e.g. 2026/01/01
LOCATION = the name of an active HR location (Step 2)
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
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_GMS_MANAGE_INSTITUTIONS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **An active HR location** LOCATION (VERIFIED: one existing location was used; read by REST `locationsV2`, Step 2). The institution only points to it; the location is not changed.
2. A primary location is required: without the location row Oracle refuses the institution with `GMS_NO_INSTLOCATION` "You must enter at least one primary location for the institution" and creates nothing (VERIFIED).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_GMS_MANAGE_INSTITUTIONS --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/ORA_GMS_GRANTS_INSTITUTION.csv" InstitutionName "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `ORA_GMS_GRANTS_INSTITUTION.csv` (InstitutionName, Description, ...), `ORA_GMS_GRANTS_INSTITUTION_TRANSLATION.csv`, `ORA_GMS_GRANTS_INSTITUTION_LOCATION.csv` (ORA_GMS_GRANTS_INSTITUTION.InstitutionName, LocationName, AwardLocation, BillingLocation, StartDateActive, PrimaryFlag ...) and 11 more child files for audits, audit findings and types, certifications, contacts, contact types and references, with their translations. If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Choose LOCATION (read only)
```bash
export PYTHONUTF8=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /hcmRestApi/resources/11.13.18.05/locationsV2 --query onlyData=true --query "q=ActiveStatus='A'" --query limit=50 --query fields=LocationName,ActiveStatus --no-open-browser --output "<RUN>/locations.json"
<PY> -I -c "import json,sys; [print(i['LocationName'], '|', i['ActiveStatus']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/locations.json"
```
The first command saves up to 50 active HR locations to a JSON file; the second prints them (name | status). Pick one as LOCATION whose name holds no person or customer name (VERIFIED: the REST read listed active locations and one of them was accepted).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --key ORA_GMS_GRANTS_INSTITUTION.csv=InstitutionName \
  --row "ORA_GMS_GRANTS_INSTITUTION.csv|InstitutionName=<NAME>|Description=<DESC>" \
  --row "ORA_GMS_GRANTS_INSTITUTION_TRANSLATION.csv|ORA_GMS_GRANTS_INSTITUTION.InstitutionName=<NAME>|Language=US|SourceLang=US|InstitutionName=<NAME>|Description=<DESC>" \
  --row "ORA_GMS_GRANTS_INSTITUTION_LOCATION.csv|ORA_GMS_GRANTS_INSTITUTION.InstitutionName=<NAME>|LocationName=<LOCATION>|AwardLocation=Y|BillingLocation=Y|StartDateActive=<START>|PrimaryFlag=Y"
```
Expect `ORA_GMS_GRANTS_INSTITUTION.csv: 1 row(s)`, `ORA_GMS_GRANTS_INSTITUTION_LOCATION.csv: 1 row(s)`, `ORA_GMS_GRANTS_INSTITUTION_TRANSLATION.csv: 1 row(s)`, every other file 0 rows and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged. The builder writes the export's headers with only the given columns filled, keeps every other file with its header only, and refuses a NAME that does not start with PREFIX or that is already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_GMS_MANAGE_INSTITUTIONS --task-name "Manage Institutions" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Grants Institution. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, then the same status for the 8 child objects (Audit, Audit Finding, Audit Type, Certification, Contact, Contact Type, Location, Reference), `Total Objects Processed: 9`, `Total Objects Succeeded: 9`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED: try 1 of the worked example created nothing; the after-export showed only the final record), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_GMS_MANAGE_INSTITUTIONS --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key ORA_GMS_GRANTS_INSTITUTION.csv=InstitutionName | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/ORA_GMS_GRANTS_INSTITUTION.csv" InstitutionName "<NAME>" "Description=<DESC>"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/ORA_GMS_GRANTS_INSTITUTION_LOCATION.csv" ORA_GMS_GRANTS_INSTITUTION.InstitutionName "<NAME>" "LocationName=<LOCATION>" "PrimaryFlag=Y" "AwardLocation=Y" "BillingLocation=Y"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem).
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run prints the row count, `(ok)` on every column line it checks and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was found for this object); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new institution that no award names changes nobody's work (GUESS).
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-08 (VERIFIED).

## Worked example (VERIFIED, 2026-12-08). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| Try 1 | `FSCRT_AA_GF_IN1` without a location: refused, `GMS_NO_INSTLOCATION`; nothing created (ProcessId 100004743605023) |
| New record | `FSCRT_AA_GF_IN2` with one primary location (award and billing), start 2026/01/01 |
| Import | ProcessId 100004743605156: 9 objects, 1 row processed, 0 failed; IMPORT: PASS |
| Export after | institution, translation and location rows added (0 -> 1 each), removed 0, changed 0: RESULT: PASS; CHECK: PASS |
