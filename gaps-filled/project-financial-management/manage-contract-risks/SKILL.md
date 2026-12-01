---
skill_id: "gosaas.gap-fills.project-financial-management.manage-contract-risks"
name: "Manage Contract Risks (GoSaaS gap fill)"
description: "Create ONE new contract risk (risk event) through FSCR's setup-task CSV export and import, then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 03, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "OKC_MANAGE_CONTRACTS_RISKS"
task_name: "Manage Contract Risks"
offering: "Project Financial Management (Enterprise Contracts)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports; one CSV import that creates one new contract risk. Plan as if it stays (this skill never deletes)."
---

# Manage Contract Risks (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains the list of risks (risk events) a person can record on a contract, for example a late-delivery or a payment risk. Each risk is one row of business object `Contract Risk Event` (`OKC_RISK_EVENT`) with a name (the key), a description, a start date and an optional end date. There is no translation file (VERIFIED: the export holds one CSV file).
Use this skill to create a **new** risk. Do not use it to change or end-date an existing one: a row with an existing name would update it.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder that holds project-financial-management\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME   = the new risk name: PREFIX + short name, upper case letters, digits, _ (e.g. GAPFILL_AB_X1). GUESS max 30 characters
DESC   = a description. Default: "GoSaaS gap fill test risk". Must not contain | or =
START  = the start date, format YYYY/MM/DD (VERIFIED: 2026/01/01). Always send it (GUESS: required, as on similar tables)
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example.
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export and import file names start with the environment name; never copy them into reports. Never open the metadata XML in a report: it holds a user name.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder (read-only; up to 3 times) and use that folder from then on.
- **Network drop during the import:** if `import.out` shows `Error: Failed calling ...` and **no** ProcessId line, do not import again at once: wait 10 minutes, then run a new export; if NAME is not in it, nothing was created and you may try once more with a NEW name. If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code OKC_MANAGE_CONTRACTS_RISKS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py` (VERIFIED on another task of this module).
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None. A risk stands alone (no parent, no lookup code, no business unit). VERIFIED

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_RISKS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 2 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and `OKC_RISK_EVENT.csv` with 4 columns: `Name`, `Description`, `StartDate`, `EndDate`. On our first run it held 0 rows (no risk existed yet); risks made by others or by earlier runs are normal. If NAME is already in `OKC_RISK_EVENT.csv`, pick another name.
REST: no REST resource for contract risks was found (`contractRisks`, `contractRiskEvents`, `riskEvents`: HTTP 404, VERIFIED), so the export compare in Step 4 is the read-back.

## Step 2. Build the package (new record only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key OKC_RISK_EVENT.csv=Name \
  --row "OKC_RISK_EVENT.csv|Name=<NAME>|Description=<DESC>|StartDate=<START>"
```
- Expect `OKC_RISK_EVENT.csv: 1 row(s)` and the ZIP path. VERIFIED. The builder copies the metadata XML unchanged and refuses a NAME without PREFIX or already in the export.
- Leave `EndDate` empty.

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_RISKS --task-name "Manage Contract Risks" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Business object: Contract Risk Event. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- `Completed with errors` and `1 rows of them failed` = nothing was created; read the `JBO-` line (JBO-27014 names a required column), fix one thing, and use a NEW name for the next try.

## Step 4. Read back (second export + compare)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_RISKS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_after/unz"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key OKC_RISK_EVENT.csv=Name --expect OKC_RISK_EVENT.csv=<NAME>
```
`RESULT: PASS` = your risk was added, nothing removed, no existing row changed. VERIFIED. If the export prints `NO ZIP`, export again into a new folder (for example `export_after2`) and use that folder in the compare; a compare that says there is no export in a folder means "export again", not "the import failed".

## Rules and limits
1. New records only; never import a full export and never send an existing name.
2. Keep both files in the package; the metadata XML unchanged.
3. Test records stay (no delete). To retire one later, an end date would do: GUESS, not tested.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 0 rows (no risk yet) |
| New record | `GAPFILL_AB_PF3_RK1`, description "GoSaaS gap fill test risk", start 2026/01/01 |
| Import | ProcessId 100004744483748: 1 row processed, 0 failed |
| Export after + compare | before 0, after 1; added 1, removed 0, changed 0: RESULT PASS |
