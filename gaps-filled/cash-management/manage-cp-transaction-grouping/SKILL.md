---
skill_id: "gosaas.gap-fills.cash-management.manage-cp-transaction-grouping"
name: "Manage Cash Positioning and Forecasting Transaction Grouping (GoSaaS gap fill)"
description: "Add a transaction grouping (cube dimension) for cash positioning and forecasting (task Manage Cash Positioning and Forecasting Transaction Grouping) through FSCR's setup-task CSV export and import. Written only: unsafe to load on a shared environment. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 03, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_CE_MANAGE_CASH_POSITIONING_AND_FORECASTING_TRANSACTION_GROUPING"
task_name: "Manage Cash Positioning and Forecasting Transaction Grouping"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only export only so far. A load would add a dimension to the environment's one cash positioning cube; no CSV delete."
---

# Manage Cash Positioning and Forecasting Transaction Grouping (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

> **Status: written (unsafe to test), not loaded.** A transaction grouping is a dimension of the one cash positioning cube of the environment. A test grouping would become part of that cube for everyone the day cash positioning is set up, and the CSV route has no delete. See "Why not loaded".

## What it is and when to use
Cash positioning and forecasting loads transactions (Payables invoices and payments, Receivables receipts and transactions, bank statements, external cash transactions) into one Essbase cube. A transaction grouping adds a dimension to that cube: a name, an interface column that carries the value, and for each source the table and column (or a default value) the value comes from (Oracle tables CE_CP_CUBE_DIMENSIONS and CE_CP_DIMENSION_SOURCES). Once the cube is created and locked, the page is read-only until the "Cash Position Data Deletion" program clears the cube (Oracle doc "How You Set Up Cash Positioning and Forecasting").
Use this skill only on an environment where cash positioning is yours to set up.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME   = the grouping name (Name, unique, at most 80 characters).
ICOL   = the interface column (InterfaceColumn, at most 100 characters). GUESS: the form TABLE.ATTRIBUTEn, e.g. CE_CP_STMT_LINES_INTERFACE.ATTRIBUTE1 (the only example in Oracle's table doc); the allowed slots are not published.
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_CE_MANAGE_CASH_POSITIONING_AND_FORECASTING_TRANSACTION_GROUPING --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. Decide first: cash positioning is set up for the whole environment. Check Step 1: rows in the export mean someone already set it up (then never add to it without the owner).
2. GUESS: Specify Cash Positioning and Forecasting Options comes first on the setup page (skill manage-cp-options), but Oracle does not call it a hard prerequisite.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_CE_MANAGE_CASH_POSITIONING_AND_FORECASTING_TRANSACTION_GROUPING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,glob,os,sys
d=sys.argv[1]
for f in sorted(glob.glob(d+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
keys={tuple(r[c] for c in ['Name']) for r in csv.DictReader(open(d+'/ORA_CE_CP_TRANSACTION_GROUPING.csv',encoding='utf-8-sig'))}
print('NAME TAKEN: pick another NAME' if tuple(sys.argv[2:]) in keys else 'NAME FREE')
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 3 files: `ASM_SETUP_CSV_METADATA.xml`, `ORA_CE_CP_TRANSACTION_GROUPING.csv` (8 columns: InterfaceColumn, Name, Description, audit), `ORA_CE_CP_DIMENSION_SOURCE.csv` (11 columns: `ORA_CE_CP_TRANSACTION_GROUPING.InterfaceColumn`, Source, SourceSystemType, SourceTable, SourceColumn, SourceDefaultValue, audit). Both had 0 rows on our environment (cash positioning not set up).

## Step 2. Build the package (offline, GUESS: never loaded)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_CE_CP_TRANSACTION_GROUPING.csv=Name \
  --row "ORA_CE_CP_TRANSACTION_GROUPING.csv|InterfaceColumn=<ICOL>|Name=<NAME>|Description=<NAME> grouping" \
  --row "ORA_CE_CP_DIMENSION_SOURCE.csv|ORA_CE_CP_TRANSACTION_GROUPING.InterfaceColumn=<ICOL>|Source=<SOURCE>|SourceSystemType=FUSION|SourceTable=<TABLE>|SourceColumn=<COLUMN>|SourceDefaultValue=<DEFAULT>"
```
- `SourceSystemType`: FUSION, EBS or THIRD_PARTY (Oracle table doc). `SourceDefaultValue` is NOT NULL in the table; Source, SourceTable, SourceColumn may be empty.
- Source codes are not published (the page shows Payables invoices, Payables payments, Receivables receipts, Receivables transactions, Bank statement, External cash transactions). Read them from a page-made grouping's export before you write rows (round trip).

## Step 3. Import (only where allowed, see the status note)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_CE_MANAGE_CASH_POSITIONING_AND_FORECASTING_TRANSACTION_GROUPING --task-name "Manage Cash Positioning and Forecasting Transaction Grouping" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
## Step 4. Read back
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_CE_MANAGE_CASH_POSITIONING_AND_FORECASTING_TRANSACTION_GROUPING --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_CE_CP_TRANSACTION_GROUPING.csv=Name \
  --expect ORA_CE_CP_TRANSACTION_GROUPING.csv=<NAME>
```
## Why not loaded (2026-12-01)
- What would change: the environment's cash positioning cube definition (CE_CP_CUBE_DIMENSIONS). Every person who later sets up or runs cash positioning would get the test dimension.
- Why it cannot be put back: the CSV route has no delete; there is no old value to restore (empty now); after the cube is built the page is locked until all cube data is deleted.
- What would make it safe: an environment where cash positioning is ours, or the cash positioning owner's written OK.

## Rules and limits
1. One cube per environment: never add a grouping to someone's set-up cube.
2. Interface column slots and source codes: GUESS until read from a page-made grouping.
3. Written from the export and Oracle's docs (tables CE_CP_CUBE_DIMENSIONS, CE_CP_DIMENSION_SOURCES; setup overview page). Not tested.
