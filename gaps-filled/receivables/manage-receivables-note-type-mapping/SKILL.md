---
skill_id: "gosaas.gap-fills.receivables.manage-receivables-note-type-mapping"
name: "Manage Receivables Note Type Mapping (GoSaaS gap fill)"
description: "Create one new note type mapping through FSCR's setup-task CSV export and FSM CSV import (ORA_OBJECT_LOOKUP / ZMM_OBJECT_LOOKUP_MAPPING package): a NEW own test object row plus a mapping of an own note type to it, in one package; read back with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 07, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_RECEIVABLES_NOTE_TYPE_MAPPING"
task_name: "Manage Receivables Note Type Mapping"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/manage-receivables-note-types (the note type)"
  - "gosaas revenue-management/scripts (build_fsm_package_cf.py, compare_fsm_exports_cf.py, read_import_log.py, rest_call.py)"
side_effects:
  - "Read-only CSV exports; one CSV import that creates one new object row (your own code) and one mapping row on it. Nothing existing is changed. Plan as if both stay (this skill never deletes)."
---

# Manage Receivables Note Type Mapping (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-07) · **GUESS** = judgment, not tested.

## What it is and when to use
A note type mapping says which note types (codes of the lookup `ZMM_NOTE_TYPE`) are offered when someone adds a note to a given **object**. The task's export holds two files: the objects (`ORA_OBJECT_LOOKUP.csv`, parent) and the mappings (`ZMM_OBJECT_LOOKUP_MAPPING.csv`, child). VERIFIED: the export scope is web application `Receivables` and mapping type `ZMM_NOTE_TYPE`; Manage Collections Note Type Mapping and this task export the same objects and mappings (same package), so a record made by one task shows in the others.

Mapping a note type to an object that people use changes the note types they see. So a **test** never maps to an existing object: it adds a **new object row with your own code** and maps your own note type to it, in the same package (VERIFIED: Oracle accepts a new object row in this package; another team's own object rows were already in the export). Nobody uses your object, so nothing anyone sees changes.

Use this skill to create a new mapping. Do not use it to change, end-date or remove mappings (a row with an existing key would update it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder (holds receivables\ and revenue-management\scripts\)
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
OBJECT = the new object code: PREFIX + short name, upper case letters, digits, _ (e.g. GAPFILL_XX_OB1). It must not exist yet. GUESS max 30 characters
NOTE   = an ENABLED note type code (LookupCode of ZMM_NOTE_TYPE): your own code made with the skill receivables/manage-receivables-note-types (VERIFIED)
```
Do not reuse the names of the worked example. In the commands below replace every `<...>` with its value.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts and `rest_call.py`: full path and `python -B` (never `-I`). Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"` (it prints only result lines). Never cat/grep the log or the metadata XML: they hold the environment name and a user name. FSCR's output file names start with the environment name: never copy them into reports.
- To look at an `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- Sign-in: if a call says HTTP 401/403 or hangs with no output, stop it and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page on port 8765; with a valid saved sign-in it returns at once). About one hour. Never print tokens, the server address or user names.

## Prerequisites
1. NOTE exists and is enabled. Make it first with the skill `receivables/manage-receivables-note-types` (or use an own code made earlier). Check:
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/ZMM_NOTE_TYPE/child/lookupCodes --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/note_types.json" > "<RUN>/rest.out" 2>&1; echo "rc=$?"
   python -I -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); print('codes',d['count'],'hasMore',d['hasMore']); print([(c['LookupCode'],c['EnabledFlag']) for c in d['items'] if c['LookupCode']==sys.argv[2]])" "<RUN>/note_types.json" <NOTE>
   ```
   Expect `rc=0` and `[('<NOTE>', 'Y')]`. VERIFIED

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_NOTE_TYPE_MAPPING --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,sys; d=sys.argv[1]; o=list(csv.DictReader(open(d+'/ORA_OBJECT_LOOKUP.csv',encoding='utf-8-sig'))); m=list(csv.DictReader(open(d+'/ZMM_OBJECT_LOOKUP_MAPPING.csv',encoding='utf-8-sig'))); print('objects',len(o),'mappings',len(m)); print('ModuleIds',len({r['ModuleId'] for r in o})); print('OBJECT exists' if any(r['ObjectCode']==sys.argv[2] for r in o) else 'OBJECT free')" "<RUN>/export_before/unz" <OBJECT>
```
Expect (VERIFIED) 3 files (`ASM_SETUP_CSV_METADATA.xml`, `ORA_OBJECT_LOOKUP.csv`, `ZMM_OBJECT_LOOKUP_MAPPING.csv`), about 20 objects or more and a few mappings (counts grow: earlier test records stay), `ModuleIds 1` and `OBJECT free`. If it prints `NO ZIP`, run the export again into a new folder (read-only; up to 3 times) and use that folder name in every later command in place of `export_before`. If `OBJECT exists`, pick another OBJECT. If `ModuleIds` is not 1, STOP (Step 2 takes the one ModuleId all object rows share).

## Step 2. Build the package (offline): new object row + mapping row
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
MOD=$(python -I -c "import csv,sys; s={r['ModuleId'] for r in csv.DictReader(open(sys.argv[1]+'/ORA_OBJECT_LOOKUP.csv',encoding='utf-8-sig'))}; print(s.pop()) if len(s)==1 else sys.exit('STOP: not one ModuleId')" "<RUN>/export_before/unz") && \
python -I "<H>/build_fsm_package_cf.py" --export-dir "<RUN>/export_before/unz" --out-dir "<RUN>/payload" --zip-name ntm_new.zip --prefix <PREFIX> \
  --key "ORA_OBJECT_LOOKUP.csv=ObjectCode" --key "ZMM_OBJECT_LOOKUP_MAPPING.csv=ORA_OBJECT_LOOKUP.ObjectCode,MappingTypeCode,MappedLookupCode" \
  --prefix-col "ORA_OBJECT_LOOKUP.csv=ObjectCode" \
  --row "ORA_OBJECT_LOOKUP.csv|ObjectCode=<OBJECT>|ObjectName=<OBJECT> test object|ObjectDesc=GoSaaS gap fill test object|DeletedFlag=N|ModuleId=$MOD" \
  --row "ZMM_OBJECT_LOOKUP_MAPPING.csv|ORA_OBJECT_LOOKUP.ObjectCode=<OBJECT>|MappingTypeCode=ZMM_NOTE_TYPE|MappedLookupCode=<NOTE>|DefaultFlag=N|EnabledFlag=Y"
```
- Expect `ORA_OBJECT_LOOKUP.csv: 1 new rows`, `ZMM_OBJECT_LOOKUP_MAPPING.csv: 1 new rows` and the ZIP path. VERIFIED. The builder refuses an OBJECT without PREFIX or one already in the export.
- `ModuleId` is read at run time from the export (all object rows share one value, VERIFIED); never type it from this page.
- `MappingTypeCode=ZMM_NOTE_TYPE` is the export's scope value. Leave `SourceObjectCode`, `MappingEndDate`, `EndDateActive` and the audit columns empty: Oracle fills `SourceObjectCode` with OBJECT itself. `DefaultFlag=N`. VERIFIED
- Both rows go in one ZIP: a child row is processed only with its parent row in the same package.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, OBJECT and NOTE before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_NOTE_TYPE_MAPPING --task-name "Manage Receivables Note Type Mapping" --zip-file "<RUN>/payload/ntm_new.zip" --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- Write down the ProcessId (the only key to the full log). FSCR may print `StatusCode: (unknown)` or `(no result yet)`: normal.
- Success (VERIFIED): `Business object: Object Lookup Mapping. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `IMPORT: PASS`. The count is the top object only; Step 4 is the proof for both rows.
- **`IMPORT: FAIL (found 0 process logs ...)` after a ProcessId was printed** usually means the script lost the connection while waiting (`WinError 10060` in `import.out`; VERIFIED in our test). The import still runs in Oracle: **never import again**. Wait 2 minutes, fetch the log, then run the `read_import_log.py` line again:
  `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code AR_MANAGE_RECEIVABLES_NOTE_TYPE_MAPPING --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt" > "<RUN>/recover.out" 2>&1`
- No ProcessId at all: do not import again; wait 10 minutes and run Step 4. If OBJECT is not in the after-export, nothing was created; try once more with a NEW OBJECT.
- Rows failed: copy the error, change one thing, retry at most 3 times; check with an export before each new try.

## Step 4. Read back: second export and compare
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_NOTE_TYPE_MAPPING --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<H>/compare_fsm_exports_cf.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key "ORA_OBJECT_LOOKUP.csv=ObjectCode" --key "ZMM_OBJECT_LOOKUP_MAPPING.csv=ORA_OBJECT_LOOKUP.ObjectCode,MappingTypeCode,MappedLookupCode" \
  --expect "ORA_OBJECT_LOOKUP.csv=<OBJECT>" --expect "ZMM_OBJECT_LOOKUP_MAPPING.csv=<OBJECT>,ZMM_NOTE_TYPE,<NOTE>" --rows-out "<RUN>/added_rows.csv"
```
`RESULT: PASS` = objects +1 and mappings +1, only your two rows added, `removed 0`, `changed 0`. VERIFIED. If it prints `NO ZIP`, export again into a new folder and use that folder in the compare. Another person's run between your two exports can also show up as added rows: then check that only your rows carry your PREFIX and that `changed 0` and `removed 0` hold.

## Rules and limits
1. New records only: a new own object and a mapping on it. Never map to an existing object in a test; never send an existing object row changed.
2. The package holds only your two rows (all 3 files kept, the metadata XML unchanged).
3. Test records stay (this skill never deletes). Record every OBJECT + NOTE pair.
4. Not tested: `DefaultFlag=Y`, end dates, mappings on objects that people use (needs the owner's approval).
5. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisite | own note type `GAPFILL_AB_AR7_NT1` (made with `manage-receivables-note-types`), enabled Y |
| Export before | 20 objects, 7 mappings, one ModuleId; OBJECT free |
| Build | object `GAPFILL_AB_AR7_OB1` + mapping (`GAPFILL_AB_AR7_OB1`, `ZMM_NOTE_TYPE`, `GAPFILL_AB_AR7_NT1`) |
| Import | ProcessId 100004744563643: Object Lookup Mapping 1 row processed, 0 failed (the log was fetched later after a dropped connection) |
| Export after + compare | objects 20 -> 21, mappings 7 -> 8, only the two rows added, removed 0, changed 0: RESULT PASS |
