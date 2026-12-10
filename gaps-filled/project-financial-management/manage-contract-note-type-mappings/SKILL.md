---
skill_id: "gosaas.gap-fills.project-financial-management.manage-contract-note-type-mappings"
name: "Manage Contract Note Type Mappings (GoSaaS gap fill)"
description: "Add ONE new note type object through FSCR's setup-task CSV export and import (rows written in full), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 11 (batch 21), 2026-12-08. Written and tested live on one test environment. NOT official FSCR."
task_code: "OKC_MANAGE_CONTRACTS_NOTE_TYPE_MAPPINGS"
task_name: "Manage Contract Note Type Mappings"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new note type object. Plan as if it stays (this skill never deletes)."
---

# Manage Contract Note Type Mappings (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-08) · **GUESS** = judgment, not tested.

## What it is and when to use
Note type mapping says which note types can be used on which object (for contracts: on which contract object). This skill adds a **new** object row and maps it to a note type (MappingTypeCode `ZMM_NOTE_TYPE`), written in full.
The export lists every object of the note mapping with its mappings (VERIFIED; all mappings use MappingTypeCode `ZMM_NOTE_TYPE`, and every object row carries the same ModuleId). This task exports the **same** files and rows as Manage Project Note Type Mapping (VERIFIED: the export lists the project mapping test objects too): run tests of the two tasks one after the other.
Use this skill to add a **new** note type object. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
OBJNAME  = a readable object name, e.g. NAME with spaces for _
NAME     = the new object code: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test contract note object"
NOTETYPE = a note type code of the lookup used by the mappings (task Manage Project Note Types / contract note types), a PREFIX note type code that already exists (reuse one from an earlier run, e.g. the code of Prerequisite 1, if your environment has it); make one with the gap skill `manage-project-note-type` only when none exists. Mapping to an existing code changes nothing on that code
MODULEID = the ModuleId of the export's object rows, read in Step 2 (never typed by hand)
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
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code OKC_MANAGE_CONTRACTS_NOTE_TYPE_MAPPINGS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **A note type** NOTETYPE (VERIFIED with the own test code `FSCRT_AA_GF_PNT1`).
2. The ModuleId of the export's object rows (Step 2). The ZMM lookup types have other module ids; do not take one from there (VERIFIED: none of them equals the id of the object rows).
The new object is a test row of the mapping only; no screen or note uses it (GUESS).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_NOTE_TYPE_MAPPINGS --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/ORA_OBJECT_LOOKUP.csv" ObjectCode "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `ORA_OBJECT_LOOKUP.csv` (ObjectCode, ObjectName, ObjectDesc, DeletedFlag, ModuleId) and `ZMM_OBJECT_LOOKUP_MAPPING.csv` (ORA_OBJECT_LOOKUP.ObjectCode, MappingTypeCode, MappedLookupCode, SourceObjectCode, DefaultFlag, EnabledFlag, end dates). If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Read the module id (read only)
Every object row of the export carries the same ModuleId (VERIFIED). Keep it in a shell variable; it is not printed:
```bash
export PYTHONUTF8=1
MODULEID=$(<PY> -I -c "import sys,csv; s={r['ModuleId'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))}; print(s.pop() if len(s)==1 else 'STOP')" "<RUN>/export_before/unz/ORA_OBJECT_LOOKUP.csv")
echo "module id read: $([ "$MODULEID" != STOP ] && [ -n "$MODULEID" ] && echo yes || echo NO)"
```
`module id read: yes` = one ModuleId; `NO` = the export holds no rows or several ModuleIds: STOP (GUESS: then read the id the existing mapped objects use; not tried). Run Step 3 in the **same** shell call as this block (shell variables do not survive between tool calls), or put the value into Step 3 yourself without printing it.

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --key ORA_OBJECT_LOOKUP.csv=ObjectCode \
  --row "ORA_OBJECT_LOOKUP.csv|ObjectCode=<NAME>|ObjectName=<OBJNAME>|ObjectDesc=<DESC>|DeletedFlag=N|ModuleId=$MODULEID" \
  --row "ZMM_OBJECT_LOOKUP_MAPPING.csv|ORA_OBJECT_LOOKUP.ObjectCode=<NAME>|MappingTypeCode=ZMM_NOTE_TYPE|MappedLookupCode=<NOTETYPE>|SourceObjectCode=<NAME>|DefaultFlag=N|EnabledFlag=Y"
```
Expect `ORA_OBJECT_LOOKUP.csv: 1 row(s)` and `ZMM_OBJECT_LOOKUP_MAPPING.csv: 1 row(s)` and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged. These export files have no audit columns (VERIFIED). The builder writes the export's headers with only the given columns filled, keeps every other file with its header only, and refuses a key that does not start with PREFIX or that is already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_NOTE_TYPE_MAPPINGS --task-name "Manage Contract Note Type Mappings" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Object Lookup Mapping. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_NOTE_TYPE_MAPPINGS --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key ORA_OBJECT_LOOKUP.csv=ObjectCode | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/ORA_OBJECT_LOOKUP.csv" ObjectCode "<NAME>" "DeletedFlag=N"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/ZMM_OBJECT_LOOKUP_MAPPING.csv" ORA_OBJECT_LOOKUP.ObjectCode "<NAME>" "MappingTypeCode=ZMM_NOTE_TYPE" "MappedLookupCode=<NOTETYPE>" "DefaultFlag=N" "EnabledFlag=Y"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem; VERIFIED).
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run prints the row count, `(ok)` on every column line it checks (a run without columns prints none) and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new note type object that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-08 (VERIFIED).

## Worked example (VERIFIED, 2026-12-08). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| New record | `FSCRT_AA_GF_CNM1`, ObjectName FSCRT AA GF CNM1, mapped to note type FSCRT_AA_GF_PNT1, DefaultFlag N, EnabledFlag Y |
| Import | ProcessId 100004744569768: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
