---
skill_id: "gosaas.gap-fills.cash-management.manage-pcf-extraction-options"
name: "Review Predictive Cash Forecasting Data Extraction Options (GoSaaS gap fill)"
description: "Set the predictive cash forecasting data extraction options (task Review Predictive Cash Forecasting Data Extraction Options) through FSCR's setup-task CSV export and import. Written only: one global row, unsafe to load on a shared environment. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 04, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_CE_PCF_REVIEW_CASH_FORECASTING_DATA_EXTRACTION_OPTIONS"
task_name: "Review Predictive Cash Forecasting Data Extraction Options"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only export only so far. A load would create the environment's one forecasting extraction row (no CSV delete)."
---

# Review Predictive Cash Forecasting Data Extraction Options (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

> **Status: written (unsafe to test), not loaded.** Predictive cash forecasting extraction options are one global row tied to the cash positioning options row (`CpOptionId`). Both are empty now, there is no old value to restore and the CSV route has no delete. See "Why not loaded".

## What it is and when to use
The options say what predictive cash forecasting extracts: extraction duration (default last 3 months), closing balance code (default closing available) and a weekly calendar. Oracle says changing the weekly calendar after use is not recommended. The feature needs an opt-in and accounting calendars first (Oracle doc "Review Predictive Cash Forecasting Data Extraction Options"). The row lives in CE_CP_OPTIONS with `PCF_SETUP_FLAG`.
Use this skill only on an environment where predictive cash forecasting is yours to set up.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
WCAL = a weekly accounting calendar name (UserPeriodSetName), read live.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_CE_PCF_REVIEW_CASH_FORECASTING_DATA_EXTRACTION_OPTIONS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. Decide first (environment-wide). Step 1 must show 0 rows; if a row exists, never send one.
2. The cash positioning options row exists (skill manage-cp-options): `CpOptionId` ties to it (GUESS: the import resolves it; never copy an id from an export).
3. The predictive cash forecasting opt-in is enabled (Oracle doc; GUESS how to check).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_CE_PCF_REVIEW_CASH_FORECASTING_DATA_EXTRACTION_OPTIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED, 2026-12-01): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml`, `ORA_CE_PCF_DATA_EXTRACTION_CONFIGURATION.csv` (11 columns: PcfSetupFlag, CpOptionId, ExtractionDuration, BalanceCode, WeeklyExtractFlag, UserPeriodSetName, audit). 0 rows on our environment.

## Step 2. Build the package (offline, GUESS: never loaded)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --new ORA_CE_PCF_DATA_EXTRACTION_CONFIGURATION.csv=UserPeriodSetName \
  --row "ORA_CE_PCF_DATA_EXTRACTION_CONFIGURATION.csv|PcfSetupFlag=Y|ExtractionDuration=<DURATION_CODE>|BalanceCode=<BALANCE_CODE>|WeeklyExtractFlag=Y|UserPeriodSetName=<WCAL>"
```
GUESS: codes and how `CpOptionId` is filled; read them from a page-made row's export first (round trip).

## Step 3. Import (only where allowed, see the status note)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_CE_PCF_REVIEW_CASH_FORECASTING_DATA_EXTRACTION_OPTIONS --task-name "Review Predictive Cash Forecasting Data Extraction Options" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
## Step 4. Read back
A second export: `ORA_CE_PCF_DATA_EXTRACTION_CONFIGURATION.csv` 0 -> 1 row.

## Why not loaded (2026-12-01)
- What would change: the environment's one predictive cash forecasting options row, today empty, which also needs the cash positioning options row (itself unsafe, see manage-cp-options).
- Why it cannot be put back: no CSV delete; no old value.
- What would make it safe: an environment where forecasting is ours, or the owner's written OK.

## Rules and limits
1. One row per environment (GUESS). Never send a row when one exists.
2. Written from the export and Oracle's docs. Not tested.
