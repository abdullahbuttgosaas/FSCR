---
skill_id: "gosaas.gap-fills.project-financial-management.manage-project-class-categories"
name: "Manage Project Class Categories (GoSaaS gap fill)"
description: "Create ONE new project class category (with its US translation row, no class codes) through FSCR's setup-task CSV export and import, then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 06, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_CLASS_CATEGORIES"
task_name: "Manage Project Class Categories"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports; one CSV import that creates one new project class category. Plan as if it stays (this skill never deletes)."
---

# Manage Project Class Categories (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains project class categories and their class codes: the ways projects are classified (for example a funding source category with codes Federal and State). The export package holds 5 files: the category (`PJF_PROJECT_CLASS_CATEGORY`) and its translation, the class codes (`PJF_PROJECT_CLASS_CODE`) and their translation, and the class code set assignments (`PJF_CLASS_CODE_ST`) (VERIFIED).
This skill creates ONE **new** category with its translation row and no class codes. It is not mandatory and not valid for any project type, so no project and no project type sees it (VERIFIED flags; the effect on pages is GUESS). Do not use it to change an existing category or code: a row with an existing name would update it. Adding class codes to your own category is possible in the same package (GUESS, not tested).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder that holds project-financial-management\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME   = the new class category name: PREFIX + short name, upper case letters, digits, _ (e.g. GAPFILL_AB_X1). GUESS max 30 characters
DESC   = a description. Default: "GoSaaS gap fill test". Must not contain | or =
START  = the start date, format YYYY/MM/DD (VERIFIED: 2026/01/01). Always send it
LANG   = the language of the translation row. Use US (VERIFIED); GUESS: use your base language if it is not US
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example.
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables at the top of the same block and use `"$NAME"`).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export and import file names start with the environment name; never copy them into reports. Never open the metadata XML in a report: it holds a user name.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder (read-only; up to 3 times) and use that folder from then on. VERIFIED (it happened once in our test of this module).
- **Network drop during the import:** if `import.out` shows `Error: Failed calling ...` and **no** ProcessId line, do not import again at once: wait 10 minutes, then run a new export; if NAME is not in it, nothing was created and you may try once more with a NEW name. If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_CLASS_CATEGORIES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None. A class category stands alone; with `AllTypesValidFlag=N` it is assigned to no project type. VERIFIED

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_CLASS_CATEGORIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 6 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `PJF_PROJECT_CLASS_CATEGORY.csv` (27 columns: `ClassCategory`, `MandatoryFlag`, `AutoaccountingFlag`, `PickOneCodeOnlyFlag`, `Description`, `StartDateActive`, `EndDateActive`, `ObjectType`, `AllowPercentFlag`, `Total100PercentFlag`, `AllTypesValidFlag`, `AttributeCategory`, `Attribute1..15`), `PJF_PROJECT_CLASS_CATEGORY_TRANSLATION.csv` (5 columns: `PJF_PROJECT_CLASS_CATEGORY.ClassCategory`, `ClassCategory`, `Language`, `SourceLang`, `Description`), `PJF_PROJECT_CLASS_CODE.csv`, `PJF_PROJECT_CLASS_CODE_TRANSLATION.csv` and `PJF_CLASS_CODE_ST.csv`. The export lists every category and code (VERIFIED: 2 categories, 4 codes, 8 set rows before our test, made by other people). If NAME is already in `PJF_PROJECT_CLASS_CATEGORY.csv`, pick another name. Some existing names end with a space: never copy them.
REST: no REST resource for class categories was found (`classCategories`, `projectClassCategories`, `projectClassificationCategories`: HTTP 404, VERIFIED), so the export compare in Step 4 is the read-back.

## Step 2. Build the package (new record only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key PJF_PROJECT_CLASS_CATEGORY.csv=ClassCategory --key PJF_PROJECT_CLASS_CATEGORY_TRANSLATION.csv=ClassCategory \
  --row "PJF_PROJECT_CLASS_CATEGORY.csv|ClassCategory=<NAME>|MandatoryFlag=N|AutoaccountingFlag=N|PickOneCodeOnlyFlag=N|Description=<DESC>|StartDateActive=<START>|ObjectType=PA_PROJECTS|AllowPercentFlag=N|Total100PercentFlag=N|AllTypesValidFlag=N" \
  --row "PJF_PROJECT_CLASS_CATEGORY_TRANSLATION.csv|PJF_PROJECT_CLASS_CATEGORY.ClassCategory=<NAME>|ClassCategory=<NAME>|Description=<DESC>|Language=<LANG>|SourceLang=<LANG>"
```
- Expect `PJF_PROJECT_CLASS_CATEGORY.csv: 1 row(s)`, `PJF_PROJECT_CLASS_CATEGORY_TRANSLATION.csv: 1 row(s)`, `0 row(s)` for the 3 other CSV files, and the ZIP path. VERIFIED. The builder copies the metadata XML unchanged and refuses a NAME without PREFIX or already in the export.
- Keep every flag `N` and `ObjectType=PA_PROJECTS` (the only object type in the export; VERIFIED). `MandatoryFlag=Y` or `AllTypesValidFlag=Y` would make the category show on (or be required for) other people's projects: never send Y in a test.
- Leave `EndDateActive`, `AttributeCategory` and `Attribute1..15` empty. VERIFIED
- The translation row repeats the name in both `PJF_PROJECT_CLASS_CATEGORY.ClassCategory` (the link to the parent) and `ClassCategory`. VERIFIED

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_CLASS_CATEGORIES --task-name "Manage Project Class Categories" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Total Objects Processed: 3`, `Total Objects Succeeded: 3`, `Total Objects Failed: 0`, with `Business object: Project Class Category. Status: Completed successfully`. The log lists 3 business objects (Project Class Code Set, Project Class Category, Project Class Code); its last count line can be `A total of 0 rows were processed` (for the empty code files), and then `read_import_log.py` prints a **false** `IMPORT: FAIL` (VERIFIED). Judge by `Total Objects Failed: 0` and the Step 4 compare, not by that last line.
- `Completed with errors` and `1 rows of them failed` = nothing was created; read the `JBO-` line (JBO-27014 names a required column), fix one thing, and use a NEW name for the next try.

## Step 4. Read back (second export + compare)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_CLASS_CATEGORIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key PJF_PROJECT_CLASS_CATEGORY.csv=ClassCategory --key PJF_PROJECT_CLASS_CATEGORY_TRANSLATION.csv=ClassCategory \
  --expect PJF_PROJECT_CLASS_CATEGORY.csv=<NAME> --expect PJF_PROJECT_CLASS_CATEGORY_TRANSLATION.csv=<NAME>
```
`RESULT: PASS` = your category and its translation row were added, nothing removed, no existing row changed (the code and set files show added 0, removed 0, changed 0). VERIFIED. If the export prints `NO ZIP`, export again into a new folder (for example `export_after2`) and use that folder in the compare; a compare that says there is no export in a folder means "export again", not "the import failed".

## Rules and limits
1. New records only; never import a full export and never send an existing name.
2. Keep all files of the export in the package (the builder writes the files you send no rows to with their header only); the metadata XML unchanged.
3. Test records stay (no delete). To retire one later, an end date would do: GUESS, not tested.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 2 categories, 2 translation rows, 4 codes, 4 code translations, 8 set rows |
| New record | `GAPFILL_AB_PF6_CC1`, every flag N, ObjectType PA_PROJECTS, start 2026/01/01, translation US, no codes |
| Import | ProcessId 100004744484669: 3 objects succeeded, 0 failed (false `IMPORT: FAIL` from the last 0-rows line) |
| Export after + compare | categories 2 -> 3, translations 2 -> 3, other files unchanged; removed 0, changed 0: RESULT PASS |
