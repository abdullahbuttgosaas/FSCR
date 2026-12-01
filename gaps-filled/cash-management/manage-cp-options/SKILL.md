---
skill_id: "gosaas.gap-fills.cash-management.manage-cp-options"
name: "Specify Cash Positioning and Forecasting Options (GoSaaS gap fill)"
description: "Set the cash positioning and forecasting options of an environment (task Specify Cash Positioning and Forecasting Options) through FSCR's setup-task CSV export and import. Written only: one global row, unsafe to load on a shared environment. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 04, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION"
task_name: "Specify Cash Positioning and Forecasting Options"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only export only so far. A load would create the environment's one options row (no CSV delete)."
---

# Specify Cash Positioning and Forecasting Options (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

> **Status: written (unsafe to test), not loaded.** These options are one global row for the whole environment. It is empty now, so there is no old value to restore, and the CSV route has no delete. A load would set cash positioning up for everyone. See "Why not loaded".

## What it is and when to use
The options say what cash positioning extracts into its cube: extraction duration (default last 2 years), reporting currency (default USD), balance code (default closing booked), balance date threshold days (default 2), transaction calendar and the time periods (accounting calendar) of the time dimension (Oracle doc "How You Set Up Cash Positioning and Forecasting"; table CE_CP_OPTIONS). After the cube is created the page locks; only the "Cash Position Data Deletion" program unlocks it. No remove or reset is documented.
Use this skill only on an environment where cash positioning is yours to set up.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
CUR  = reporting currency, e.g. USD.
CAL  = an accounting calendar name (UserPeriodSetName) and TCAL a transaction calendar name; read both live.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. Decide first (environment-wide). Step 1 must show 0 rows in `ORA_CE_CP_OPTION.csv`; if a row exists, someone owns the setup: never send a row (it would update theirs).
2. CAL and TCAL exist (GUESS: read accounting calendars from task Manage Accounting Calendars' export, transaction calendars from Manage Transaction Calendars).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED, 2026-12-01): `ZIP written`; 3 files: `ASM_SETUP_CSV_METADATA.xml`, `ORA_CE_CP_OPTION.csv` (10 columns: ExtractionDuration, ReportingCurrency, BalanceCode, BalanceDateThreshold, DefaultTransactionCalendar, audit), `ORA_CE_CP_OPTION_TIME_DIM.csv` (7 columns: LockFlag, UserPeriodSetName, audit). Both 0 rows on our environment.
Row counts only: `python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig')))) for f in glob.glob(sys.argv[1]+'/*.csv')]" "<RUN>/export_before/unz"`

## Step 2. Build the package (offline, GUESS: never loaded)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --new ORA_CE_CP_OPTION.csv=ReportingCurrency \
  --row "ORA_CE_CP_OPTION.csv|ExtractionDuration=<DURATION_CODE>|ReportingCurrency=<CUR>|BalanceCode=<BALANCE_CODE>|BalanceDateThreshold=2|DefaultTransactionCalendar=<TCAL>" \
  --row "ORA_CE_CP_OPTION_TIME_DIM.csv|LockFlag=N|UserPeriodSetName=<CAL>"
```
GUESS: the duration and balance codes (the page shows "Last 2 years", "Closing booked"); read them from a page-made row's export before writing them (round trip).

## Step 3. Import (only where allowed, see the status note)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION --task-name "Specify Cash Positioning and Forecasting Options" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
## Step 4. Read back
A second export: `ORA_CE_CP_OPTION.csv` 0 -> 1 and `ORA_CE_CP_OPTION_TIME_DIM.csv` 0 -> 1 rows (compare with `compare_exports.py ... --key ORA_CE_CP_OPTION.csv=ReportingCurrency --key ORA_CE_CP_OPTION_TIME_DIM.csv=UserPeriodSetName`).

## Why not loaded (2026-12-01)
- What would change: the one cash positioning options row of the environment (CE_CP_OPTIONS, no ledger, business unit or legal entity column), today empty.
- Why it cannot be put back: no CSV delete; no old value (empty); once a cube is built the row locks.
- What would make it safe: an environment where cash positioning is ours, or the owner's written OK.

## Rules and limits
1. One row per environment (GUESS from the table: no ledger/BU/LE column). Never send a row when one exists.
2. Written from the export and Oracle's docs (CE_CP_OPTIONS table; setup overview). Not tested.
