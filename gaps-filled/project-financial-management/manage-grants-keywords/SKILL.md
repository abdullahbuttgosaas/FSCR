---
skill_id: "gosaas.gap-fills.project-financial-management.manage-grants-keywords"
name: "Manage Keywords (GoSaaS gap fill)"
description: "Create ONE new grants keyword (with its US translation row) through FSCR's setup-task CSV export and import, then prove it with a second export and REST. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 02, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_GMS_MANAGE_KEYWORDS"
task_name: "Manage Keywords"
offering: "Project Financial Management (Grants Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports and REST GETs; one CSV import that creates one new keyword. Plan as if it stays (this skill never deletes)."
---

# Manage Keywords (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains the keywords that describe grants awards and proposals. Each record has a name (the key), a description, a start date and an optional end date, plus one translation row per language.
Use this skill to create a **new** record. Do not use it to change or end-date an existing one: a row with an existing name would update it.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder that holds project-financial-management\scripts\ (and common-features\scripts\rest_call.py)
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME   = the new KeywordName: PREFIX + short name, upper case letters, digits, _ (e.g. GAPFILL_AB_X1). GUESS max 30 characters
DESC   = a description. Default: "GoSaaS gap fill test record". Must not contain | or =
START  = the start date, format YYYY/MM/DD (VERIFIED: 2026/01/01). Required
LANG   = the language of the translation row. Use US (VERIFIED); GUESS: use your base language if it is not US
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example.
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export and import file names start with the environment name; never copy them into reports. Never open the metadata XML in a report: it holds a user name.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder (read-only; up to 3 times) and use that folder from then on.
- **Network drop during the import:** if `import.out` shows `Error: Failed calling ...` and **no** ProcessId line, do not import again at once: wait 10 minutes, then run a new export; if NAME is not in it, nothing was created and you may try once more with a NEW name. If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_GMS_MANAGE_KEYWORDS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py` (VERIFIED on another task of this module: the import had completed).
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None. The record stands alone (no parent, no lookup code). VERIFIED

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_GMS_MANAGE_KEYWORDS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 3 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `ORA_GMS_GRANTS_KEYWORD.csv` (4 columns: `KeywordName`, `Description`, `EndDateActive`, `StartDateActive`) and `ORA_GMS_GRANTS_KEYWORD_TRANSLATION.csv` (5 columns). The export lists every record of the task with its translation rows; on our first run both files held 0 rows (no record existed yet). Records from earlier runs are normal. If NAME is already in `ORA_GMS_GRANTS_KEYWORD.csv`, pick another name.
Also check by REST that NAME is free (the REST list holds every keyword, VERIFIED):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/grantsKeywords" \
  --query onlyData=true --query "q=KeywordName='<NAME>'" --no-open-browser --output "<RUN>/kw_before.json" > "<RUN>/rest1.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('found', d['count'])" "<RUN>/kw_before.json"
```
`found 0` = free. Run `rest_call.py` with `python -B` (never `-I`: FSCR's sign-in needs packages from the user site on Windows).

## Step 2. Build the package (new record only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_GMS_GRANTS_KEYWORD.csv=KeywordName --key ORA_GMS_GRANTS_KEYWORD_TRANSLATION.csv=ORA_GMS_GRANTS_KEYWORD.KeywordName \
  --row "ORA_GMS_GRANTS_KEYWORD.csv|KeywordName=<NAME>|Description=<DESC>|StartDateActive=<START>" \
  --row "ORA_GMS_GRANTS_KEYWORD_TRANSLATION.csv|ORA_GMS_GRANTS_KEYWORD.KeywordName=<NAME>|KeywordName=<NAME>|Description=<DESC>|Language=<LANG>|SourceLang=<LANG>"
```
- Expect `ORA_GMS_GRANTS_KEYWORD.csv: 1 row(s)`, `ORA_GMS_GRANTS_KEYWORD_TRANSLATION.csv: 1 row(s)` and the ZIP path. VERIFIED. The builder copies the metadata XML unchanged and refuses a NAME without PREFIX or already in the export.
- `StartDateActive` is **required**: without it Oracle refuses the row with `JBO-27014: Attribute StartDateActive in KeywordEO is required` and creates nothing (VERIFIED, our first try). Leave `EndDateActive` empty.
- The translation row repeats the name in both `ORA_GMS_GRANTS_KEYWORD.KeywordName` (the link to the parent) and `KeywordName` (the translated name). VERIFIED

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_GMS_MANAGE_KEYWORDS --task-name "Manage Keywords" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Business object: Grants Keyword. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed` (the log counts only the top object; Step 4 proves the translation row), `IMPORT: PASS`.
- `Completed with errors` and `1 rows of them failed` = nothing was created; read the `JBO-` line, fix one thing, and use a NEW name for the next try.

## Step 4. Read back (second export + compare)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_GMS_MANAGE_KEYWORDS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_GMS_GRANTS_KEYWORD.csv=KeywordName --key ORA_GMS_GRANTS_KEYWORD_TRANSLATION.csv=ORA_GMS_GRANTS_KEYWORD.KeywordName+Language \
  --expect ORA_GMS_GRANTS_KEYWORD.csv=<NAME> --expect ORA_GMS_GRANTS_KEYWORD_TRANSLATION.csv=<NAME>+<LANG>
```
`RESULT: PASS` = your record and its translation row were added, nothing removed, no existing row changed (audit columns ignored). VERIFIED. If it prints `NO ZIP`, export again into a new folder (for example `export_after2`) and use that folder in the compare; a compare that says there is no export in a folder means "export again", not "the import failed". The export shows the start date as `YYYY/MM/DD` (VERIFIED).
Then read the record by REST (same command as the Step 1 check, output `kw_after.json`): expect `found 1`. REST `grantsKeywords` shows the start date as `FromDate` (`2026-01-01`) and gives the record a `KeywordId` (VERIFIED). Never copy that id into another skill.

## Rules and limits
1. New records only; never import a full export and never send an existing name.
2. Keep all 3 files in the package; the metadata XML unchanged.
3. Test records stay (no delete). To retire one later, an end date would do: GUESS, not tested.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 0 rows in both files (no record yet) |
| Try 1 | name without a start date: `Completed with errors`, JBO-27014 StartDateActive required; a new export showed nothing was created |
| New record | `GAPFILL_AB_PF2_KW2`, description "GoSaaS gap fill test record", start 2026/01/01, translation US |
| Import | ProcessId 100004744483539: 1 row processed, 0 failed |
| Export after + compare | 1 + 1 rows added (record + US translation), removed 0, changed 0: RESULT PASS |
| REST grantsKeywords | found 1, FromDate 2026-01-01 |
