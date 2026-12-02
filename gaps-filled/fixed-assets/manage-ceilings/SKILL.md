---
skill_id: "gosaas.gap-fills.fixed-assets.manage-ceilings"
name: "Manage Ceilings (GoSaaS gap fill)"
description: "Create a NEW Fixed Assets ceiling (ceiling type plus one ceiling limit row) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 01, 2026-12-02. Written and tested live on one test environment. NOT official FSCR."
task_code: "FA_MANAGE_CEILING"
task_name: "Manage Ceilings"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new ceiling (set COMMON) and one limit row. A ceiling acts only when someone assigns it to an asset or category. No delete by CSV."
---

# Manage Ceilings (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
A ceiling caps the depreciation expense or the cost that may be depreciated for an asset (for example a luxury car limit). The ceiling header (`ORA_FA_CEILING_TYPE.csv`: name, set, type, currency) has one or more limit rows (`FA_CEILING.csv`: start date, year of life, limit). Use this skill to add **one new ceiling** with one limit row. Existing assets are not touched: a ceiling acts only when a person picks it on an asset or category default. Never send a ceiling name that already exists (same name = update).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
CEILING = the new ceiling name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_CL1. Our 17-character name was accepted (VERIFIED); limit GUESS 30.
TYPE    = DEPRN EXP CEILING (depreciation expense ceiling, VERIFIED). Other type values (cost ceiling): GUESS, not tested.
CURR    = a currency code, e.g. USD (VERIFIED).
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code FA_MANAGE_CEILING --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites
None. A ceiling needs no book or category (VERIFIED: imported with only the columns below).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_CEILING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `FA_CEILING.csv` and `ORA_FA_CEILING_TYPE.csv` (+ the metadata XML). Rows = the ceilings that already exist (ours: 1 before the test). CEILING must not be in `ORA_FA_CEILING_TYPE.csv` (the builder checks).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key ORA_FA_CEILING_TYPE.csv=CeilingName \
  --row "ORA_FA_CEILING_TYPE.csv|CeilingName=<CEILING>|SetCode=COMMON|CeilingType=DEPRN EXP CEILING|CurrencyCode=<CURR>|Description=<CEILING> test ceiling" \
  --row "FA_CEILING.csv|ORA_FA_CEILING_TYPE.CeilingName=<CEILING>|ORA_FA_CEILING_TYPE.SetCode=COMMON|StartDate=2025/01/01|YearOfLife=1|Limit=10000"
```
Expect (VERIFIED): `FA_CEILING.csv: 1 row(s)`, `ORA_FA_CEILING_TYPE.csv: 1 row(s)`, a ZIP line. Dates are `YYYY/MM/DD` (VERIFIED). The builder STOPs when CEILING does not start with PREFIX or is already in the export.

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code FA_MANAGE_CEILING --task-name "Manage Ceilings"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log).

Success (VERIFIED): `Business object: Fixed Asset Ceiling. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, then `Fixed Asset Cost Ceiling`, `Fixed Asset Expense Ceiling`, `Fixed Asset Ceiling Type` each `Completed successfully`, `Total Objects Succeeded: 4`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export, compare)
There is no REST resource for ceilings (GUESS; none found). The proof is a second export compared with the first.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_CEILING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_FA_CEILING_TYPE.csv=CeilingName --expect ORA_FA_CEILING_TYPE.csv=<CEILING>
```
`RESULT: PASS` (VERIFIED) = `ORA_FA_CEILING_TYPE.csv` added 1 (CEILING), `FA_CEILING.csv` added 1 (CEILING+COMMON+2025/01/01+1++10000...), removed 0, changed 0.

## Rules and limits
1. New ceilings only, with your PREFIX. Never send an existing ceiling name.
2. Test ceilings stay (no delete by CSV); nobody uses them unless they are assigned.
3. Tested on one environment, release 26D, type DEPRN EXP CEILING only.

## Worked example (VERIFIED, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 1 ceiling, 1 limit row |
| New ceiling | `GAPFILL_AB_F1_CL1`, set COMMON, DEPRN EXP CEILING, USD, limit 10000 from 2025/01/01, year 1 |
| Import | ProcessId 100004744497127: 4 objects succeeded, 0 failed |
| Compare | ceilings 1 -> 2, limits 1 -> 2; RESULT: PASS |
