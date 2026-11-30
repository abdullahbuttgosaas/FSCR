---
skill_id: "gosaas.gap-fills.cash-management.manage-cash-management-lookups"
name: "Manage Cash Management Lookups (GoSaaS gap fill)"
description: "Add a NEW, disabled code to an extensible Cash Management lookup type (task Manage Cash Management Lookups) through FSCR's setup-task CSV export and import, then prove it with REST standardLookups before and after. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 02, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_CASH_MANAGEMENT_LOOKUPS"
task_name: "Manage Cash Management Lookups"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one disabled code to an extensible Cash Management lookup type. A disabled code shows in no list. No delete by CSV."
---

# Manage Cash Management Lookups (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
Cash Management lookups are code lists of the Cash Management module (module key `CE`). Only some types allow new codes (customization level `E` = extensible or `U` = user); level `S` types are system types. This skill adds **one new, disabled code** to an extensible Cash Management type. A disabled code is not shown in lists, so nothing changes for users.
Never change an existing code (same code = update) and never add codes to a level `S` type. Read-back: REST `standardLookups` (type and all its codes, before and after; VERIFIED). The task export holds only user-made rows of the module, so it is empty until someone adds one (VERIFIED: 0 rows before our test).

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
TYPE = an extensible Cash Management lookup type, read live in Prerequisite 1 (ours: CE_INTERNAL_BALANCE_CODES, "Internal Balance Codes").
CODE = the new code: PREFIX + short name (upper case, digits, _), at most 30 characters, e.g. GAPFILL_AB_LK1.
MEANING = its meaning, unique in TYPE, at most 80 characters, e.g. "GAPFILL AB LK1".
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_CASH_MANAGEMENT_LOOKUPS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. Find the Cash Management types and their level (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups" \
  --query "q=LookupType LIKE 'CE_%'" --query onlyData=true --query limit=500 --no-open-browser --timeout 120 --output "<RUN>/ce_types.json"
python -I -c "import json,sys; [print(i['LookupType'], i.get('CustomizationLevel'), i.get('Meaning')) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/ce_types.json"
```
Pick TYPE with level `E` or `U` (VERIFIED on our environment: 2 types, only `CE_INTERNAL_BALANCE_CODES` is `E`). No `E`/`U` type: stop and report; this skill does not create new types.
`rest_call.py` prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line (never the server address or a token); read the JSON only through the filter shown.
2. Read TYPE and ALL its codes before the import (the builder and the read-back need both files):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>" \
  --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/type_before.json"
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes" \
  --query limit=500 --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/codes_before.json"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('codes', d['count'], [c['LookupCode'] for c in d['items']])" "<RUN>/codes_before.json"
```
VERIFIED: both `HTTP 200`; `CE_INTERNAL_BALANCE_CODES` had 10 codes (CLAV, CLBD, OPAV, OPBD and 6 `ORA_` codes) before our test codes. CODE must not be in the list. Do not use `expand=lookupCodes` (it returns only the first 25 codes).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_LOOKUPS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect (VERIFIED): `ZIP written`; 4 CSV files `FUN_APP_GENERIC_LOOKUP.csv`, `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv` (+ the metadata XML). Rows: 0 on an environment where nobody added Cash Management codes yet; earlier test codes make the code files grow.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/generic_lookup_package.py" \
  --export-dir "<RUN>/export_before/unz" --type-json "<RUN>/type_before.json" --codes-json "<RUN>/codes_before.json" \
  --out "<RUN>/payload/new.zip" --prefix <PREFIX> --code <CODE> --meaning "<MEANING>" --desc "<CODE> test code" \
  --module-key CE --enabled N
```
Expect (VERIFIED): `TYPE <TYPE> level E codes <n>`, `FUN_APP_GENERIC_LOOKUP.csv: 1 row(s)`, `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv: 1 row(s)`, both type files `0 row(s)`, `ZIP <path>`. The builder STOPs on a level `S` type, a CODE without PREFIX, a CODE or MEANING already used. `--module-key CE` is required (the builder's default is EXM, an Expenses key).

## Step 3. Import
Approval: the person must approve the environment, the task, TYPE and CODE before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_LOOKUPS --task-name "Manage Cash Management Lookups" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: the log may first show `Business object: Financials Generic Lookup. Status: In progress` with `A total of 0 rows were processed. 0 rows of them failed` (an earlier poll), then `Business object: Financials Generic Lookup. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (REST, before / after)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>" \
  --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/type_after.json"
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes" \
  --query limit=500 --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/codes_after.json"
python -I "<GAPS>/cash-management/scripts/lookup_readback.py" "<RUN>" <CODE> N
```
`READBACK: PASS` (VERIFIED) = type changed `[]`, codes before n after n+1, added `[CODE]`, removed 0, changed 0, CODE with your MEANING and `EnabledFlag N`.

## Rules and limits
1. New, disabled codes only, on an `E`/`U` type. Never change or disable an existing code.
2. Test codes stay (no delete by CSV).
3. Tested on one environment, release 26D, type CE_INTERNAL_BALANCE_CODES.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisite 1 | 2 CE types; CE_INTERNAL_BALANCE_CODES level E |
| Prerequisite 2 | 10 codes before |
| New code | `GAPFILL_AB_C2_LK1`, meaning "GAPFILL AB C2 LK1", disabled |
| Import | ProcessId 100004744458797: 1 row processed, 0 failed |
| REST after | 10 -> 11 codes; READBACK: PASS |
