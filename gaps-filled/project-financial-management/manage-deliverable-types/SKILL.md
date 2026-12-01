---
skill_id: "gosaas.gap-fills.project-financial-management.manage-deliverable-types"
name: "Manage Deliverable Types (GoSaaS gap fill)"
description: "Create ONE new project deliverable type (with its US translation row) through FSCR's setup-task CSV export and import, then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 05, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJE_MANAGE_DELIVERABLE_TYPES"
task_name: "Manage Deliverable Types"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports; one CSV import that creates one new deliverable type. Plan as if it stays (this skill never deletes)."
---

# Manage Deliverable Types (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains deliverable types: the kinds of project deliverables (for example design documents or test scripts) that project managers pick when they add a deliverable to a project. Each type is one row of business object `Project Deliverable Type` (`PJT_PROJECT_DELIVERABLE_TYPE`) with a name (the key), a deliverable type class, a description, start and end dates and an enterprise id, plus one translation row per language (VERIFIED).
Use this skill to create a **new** type. Do not use it to change or end-date an existing one: a row with an existing name would update it. A new type is not used by anything until a deliverable is created with it.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder that holds project-financial-management\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME   = the new deliverable type name: PREFIX + short name, upper case letters, digits, _ (e.g. GAPFILL_AB_X1). GUESS max 30 characters
DESC   = a description. Default: "GoSaaS gap fill test". Must not contain | or =
START  = the start date, format YYYY/MM/DD (VERIFIED: 2026/01/01). Always send it
CLASS  = the deliverable type class. Use DOCUMENT (VERIFIED: the class of the types people made; the other classes in the export, such as GENERAL, PJE_ISSUES, PLM_* and PON_NEGOTIATION, are seeded integration classes: GUESS, do not use them for a test)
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
- **Network drop during the import:** if `import.out` shows `Error: Failed calling ...` and **no** ProcessId line, do not import again at once: wait 10 minutes, then run a new export; if NAME is not in it, nothing was created and you may try once more with a NEW name. If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJE_MANAGE_DELIVERABLE_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None. A deliverable type stands alone (no parent record, no business unit). VERIFIED

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJE_MANAGE_DELIVERABLE_TYPES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 3 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `PJT_PROJECT_DELIVERABLE_TYPE.csv` (6 columns: `Name`, `DeliverableTypeClass`, `Description`, `EndDateActive`, `StartDateActive`, `EnterpriseId`) and `PJT_PROJECT_DELIVERABLE_TYPE_TRANSLATION.csv` (5 columns: `PJT_PROJECT_DELIVERABLE_TYPE.Name`, `Description`, `Language`, `Name`, `SourceLang`). The export lists every type with its translation rows (VERIFIED: 11 before our test, seeded and made by other people). If NAME is already in the export, pick another name. Some existing names end with a space: never copy them.
REST: no REST resource for deliverable types was found (`deliverableTypes`, `projectDeliverableTypes`: HTTP 404, VERIFIED), so the export compare in Step 4 is the read-back.

## Step 2. Build the package (new record only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key PJT_PROJECT_DELIVERABLE_TYPE.csv=Name --key PJT_PROJECT_DELIVERABLE_TYPE_TRANSLATION.csv=Name \
  --row "PJT_PROJECT_DELIVERABLE_TYPE.csv|Name=<NAME>|DeliverableTypeClass=<CLASS>|Description=<DESC>|StartDateActive=<START>" \
  --row "PJT_PROJECT_DELIVERABLE_TYPE_TRANSLATION.csv|PJT_PROJECT_DELIVERABLE_TYPE.Name=<NAME>|Name=<NAME>|Description=<DESC>|Language=<LANG>|SourceLang=<LANG>"
```
- Expect `PJT_PROJECT_DELIVERABLE_TYPE.csv: 1 row(s)`, `PJT_PROJECT_DELIVERABLE_TYPE_TRANSLATION.csv: 1 row(s)` and the ZIP path. VERIFIED. The builder copies the metadata XML unchanged and refuses a NAME without PREFIX or already in the export.
- Leave `EnterpriseId` and `EndDateActive` empty: Oracle fills `EnterpriseId` itself (VERIFIED: the after-export shows 1, the same as every other row). Never copy an id from an export.
- The translation row repeats the name in both `PJT_PROJECT_DELIVERABLE_TYPE.Name` (the link to the parent) and `Name` (the translated name). VERIFIED

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJE_MANAGE_DELIVERABLE_TYPES --task-name "Manage Deliverable Types" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Business object: Project Deliverable Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed` (the log counts only the top object; Step 4 proves the translation row), `IMPORT: PASS`.
- `Completed with errors` and `1 rows of them failed` = nothing was created; read the `JBO-` line (JBO-27014 names a required column), fix one thing, and use a NEW name for the next try.

## Step 4. Read back (second export + compare)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJE_MANAGE_DELIVERABLE_TYPES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key PJT_PROJECT_DELIVERABLE_TYPE.csv=Name --key PJT_PROJECT_DELIVERABLE_TYPE_TRANSLATION.csv=PJT_PROJECT_DELIVERABLE_TYPE.Name \
  --expect PJT_PROJECT_DELIVERABLE_TYPE.csv=<NAME> --expect PJT_PROJECT_DELIVERABLE_TYPE_TRANSLATION.csv=<NAME>
```
`RESULT: PASS` = your type and its translation row were added, nothing removed, no existing row changed. VERIFIED. If the export prints `NO ZIP`, export again into a new folder (for example `export_after2`) and use that folder in the compare; a compare that says there is no export in a folder means "export again", not "the import failed".

## Rules and limits
1. New records only; never import a full export and never send an existing name.
2. Keep all files of the export in the package (the builder writes the files you send no rows to with their header only); the metadata XML unchanged.
3. Test records stay (no delete). To retire one later, an end date would do: GUESS, not tested.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 11 types, 11 translation rows |
| New record | `GAPFILL_AB_PF5_DT1`, class DOCUMENT, description "GoSaaS gap fill test", start 2026/01/01, translation US |
| Import | ProcessId 100004744482910: 1 row processed, 0 failed |
| Export after + compare | 11 -> 12 in both files; added 1 + 1, removed 0, changed 0: RESULT PASS; EnterpriseId filled as 1 |
