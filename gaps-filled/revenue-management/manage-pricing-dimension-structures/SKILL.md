---
skill_id: "gosaas.gap-fills.revenue-management.manage-pricing-dimension-structures"
name: "Manage Pricing Dimension Structures for Revenue Management (GoSaaS gap fill)"
description: "Create ONE new pricing dimension structure with one segment on the Revenue Management key flexfield (VRM) through FSCR's setup-task CSV export and import, then prove it with REST keyFlexfields before and after. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 02, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_STRUCTURES"
task_name: "Manage Pricing Dimension Structures for Revenue Management"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. The key flexfield row is sent unchanged as the parent. A disabled structure stays for good. No delete by CSV."
---

# Manage Pricing Dimension Structures for Revenue Management (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
Pricing dimension structures are the structures of the Revenue Management key flexfield `VRM` (Pricing Dimensions Flexfield): each structure lists the segments (country, customer class, value, volume ...) of one pricing dimension. This skill creates one NEW, DISABLED structure with one segment that uses your own value set. Oracle's seeded structures are not in the export (VERIFIED: the export is empty until a first structure is loaded), so the proof is REST.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new structure code and name: PREFIX + short suffix; at most 30 characters (GUESS; 18 characters were VERIFIED)
SEG    = the new segment code: PREFIX + short suffix (at most 30 characters); SEGIDENT = its identifier (letters and digits, first letter lower case)
VS     = YOUR OWN value set code (Prerequisite 1)
COL    = a segment column: `SEGMENT1` is VERIFIED for a new structure (columns are per structure; the seeded ones use SEGMENT1 to SEGMENT4)
APPID  = the key flexfield's application id, read in Prerequisite 2 (VERIFIED: 10455)
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_STRUCTURES --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
1. Your own independent value set: run the skill `manage-pricing-dimension-value-sets` (same folder) with a NEW name, or use one you made. Check it:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/revenue-management/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<VS>'" --query onlyData=true --no-open-browser --output "<RUN>/vs.json" > "<RUN>/vs.log" 2>&1
python -I -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); print(d['count'])" "<RUN>/vs.json"
```
It must print `1`.
2. Read the key flexfield with its structures and segments BEFORE (read only; the proof needs it):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/revenue-management/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/keyFlexfields --query "q=KeyFlexfieldCode='VRM'" --query "expand=structures.segments" --query onlyData=true --no-open-browser --output "<RUN>/kff_before.json" > "<RUN>/rest1.log" 2>&1
python -I -c "import json,sys; i=json.load(open(sys.argv[1],encoding='utf-8'))['items'][0]; print(i['ApplicationId'], i['DeploymentStatus'], [(s['StructureCode'],len(s.get('segments',[]))) for s in i['structures']])" "<RUN>/kff_before.json"
```
VERIFIED: `10455 DEPLOYED` and the 4 seeded structures (`VRM- Country Zone`, `VRM- Country and Class`, `VRM- Value Band`, `VRM- Volume Band`) plus one structure per earlier test run; NAME must not be among them. Use the printed application id as APPID.

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_STRUCTURES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and 7 key flexfield CSVs (`FND_APP_KEY_FLEXFIELD.csv`, `KEY_FLEXFIELD_STRUCTURE.csv`, `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv`, `..._STRUCTURE_INSTANCE.csv`, `..._STRUCTURE_INSTANCE_SEGMENT.csv`, `..._SEGMENT_LABEL.csv`, `..._STRUCTURE_SEGMENT_LABEL.csv`), with 0 rows before any structure was ever loaded; once a first structure exists (it does now, from earlier tests) the export lists the key flexfield and ALL its structures, the seeded ones too, so expect rows.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key KEY_FLEXFIELD_STRUCTURE.csv=StructureCode \
  --row "FND_APP_KEY_FLEXFIELD.csv|KeyFlexfieldCode=VRM|ApplicationId=<APPID>" \
  --row "KEY_FLEXFIELD_STRUCTURE.csv|FND_APP_KEY_FLEXFIELD.KeyFlexfieldCode=VRM|FND_APP_KEY_FLEXFIELD.ApplicationId=<APPID>|StructureCode=<NAME>|Name=<NAME>|Description=<NAME> test|Delimiter=-|EnabledFlag=N" \
  --row "ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv|FND_APP_KEY_FLEXFIELD.KeyFlexfieldCode=VRM|FND_APP_KEY_FLEXFIELD.ApplicationId=<APPID>|KEY_FLEXFIELD_STRUCTURE.StructureCode=<NAME>|SegmentCode=<SEG>|SegmentIdentifier=<SEGIDENT>|ColumnName=<COL>|Name=<SEG>|Description=<SEG> test|Prompt=<SEG>|ShortPrompt=<SEG>|SequenceNumber=1|EnabledFlag=Y|DisplayWidth=30|DefaultValueSetCode=<VS>"
```
Expect (VERIFIED): `FND_APP_KEY_FLEXFIELD.csv: 1 row(s)` (the parent, unchanged: only its two key values), `KEY_FLEXFIELD_STRUCTURE.csv: 1 row(s)`, `..._STRUCTURE_SEGMENT.csv: 1 row(s)`, the other files `0 row(s)`, `ZIP: ...`. A child row is processed only with its parent row in the same ZIP; the structure is disabled (`EnabledFlag N`) so no screen offers it.

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_STRUCTURES --task-name "Manage Pricing Dimension Structures for Revenue Management"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Application Key Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed` (parent, structure, segment), `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_STRUCTURES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/revenue-management/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/keyFlexfields --query "q=KeyFlexfieldCode='VRM'" --query "expand=structures.segments" --query onlyData=true --no-open-browser --output "<RUN>/kff_after.json" > "<RUN>/rest2.log" 2>&1
python -I -c "import json,sys; b=json.load(open(sys.argv[1],encoding='utf-8'))['items'][0]; a=json.load(open(sys.argv[2],encoding='utf-8'))['items'][0]; bs={s['StructureCode']:[g['SegmentCode'] for g in s.get('segments',[])] for s in b['structures']}; as_={s['StructureCode']:[g['SegmentCode'] for g in s.get('segments',[])] for s in a['structures']}; print('structures', len(bs), '->', len(as_)); print('new', {k:v for k,v in as_.items() if k not in bs}); print('old changed', [k for k in bs if bs[k]!=as_.get(k)]); print(b['DeploymentStatus'],'->',a['DeploymentStatus']); print('enabled', [(s['StructureCode'],s['EnabledFlag']) for s in a['structures'] if s['StructureCode'] not in bs])" "<RUN>/kff_before.json" "<RUN>/kff_after.json"
```
Expect (VERIFIED, first run; later runs show N -> N+1): `new {'<NAME>': ['<SEG>']}`, `old changed []`, `DEPLOYED -> DEPLOYED`, `enabled [('<NAME>', 'N')]`. This REST compare is the main proof. The export after the import now lists the key flexfield and every structure (the seeded ones too): you may check that your structure and segment rows are in it.

## Rules and limits
1. New structures only, disabled in a test. Never send a changed seeded structure, instance or segment.
2. Structure instances (`..._STRUCTURE_INSTANCE.csv`) were NOT loaded and no flexfield deployment was run (`DeploymentStatus` stayed DEPLOYED); an enabled structure that should be used on screens needs an instance and a deploy (GUESS, not tested).
3. The key flexfield row is sent only with its key values; never change its other attributes.
4. Tested with one segment on SEGMENT1 and an independent value set; other columns are GUESS.
5. Test records stay (no delete by CSV). Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Prerequisites | value set `GAPFILL_AB_RV2_VS1` (count 1); key flexfield `VRM`, application 10455, DEPLOYED, 4 seeded structures |
| Export before | all 7 files 0 rows |
| New structure | `GAPFILL_AB_RV2_ST1` (disabled) with segment `GAPFILL_AB_RV2_SG1` on SEGMENT1 |
| Import | ProcessId 100004744532343: 3 rows processed, 0 failed |
| Read back | REST: structures 4 -> 5, new segment present, old structures unchanged, DEPLOYED -> DEPLOYED; export after lists the key flexfield, 5 structures, 11 segments |
