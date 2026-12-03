---
skill_id: "gosaas.gap-fills.revenue-management.manage-revenue-system-options"
name: "Manage System Options for Revenue Management (GoSaaS gap fill)"
description: "Create the Revenue Management system options (one global row plus per-ledger options) through FSCR's setup-task CSV import. WRITTEN, NOT TESTED: it would create the environment's only system options row for good. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 05, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS"
task_name: "Manage System Options for Revenue Management"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. Would create the global Revenue Management system options row (processors, rounding, exchange rate type) and ledger options. No delete by CSV. No delete by CSV."
---

# Manage System Options for Revenue Management (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
The system options hold the settings every Revenue Management process uses (number of processors, processing unit size, rounding rule, invalid line handling, reference currency) plus per-ledger options (thresholds, liability segments) and default sources. **STATUS: WRITTEN, UNSAFE TO TEST (2026-12-03): uses up a permanent slot.** The export is EMPTY on our environment: the system options exist only as ONE global row that Revenue Management shares, and a CSV load would create it for good with values we guess (no delete by CSV, no REST resource, nobody to compare with). It changes a setting other people's work will use and cannot be put back.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
LEDGER = the name of an existing ledger (read live by REST `ledgers` or the export of another task)
OPTIONS = values of the single global row (see Step 2)
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
A ledger for the ledger option rows (read live). Nothing else.

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_VRM_NEW_SYSTEM_OPTION.csv` (47 columns), `ORA_VRM_LEDGER_OPTION.csv` (244), `ORA_VRM_NEW_APP_SOURCE.csv` (74) and `ORA_VRM_NEW_AR_SOURCE.csv` (42), all with 0 rows. If the system option file already has its one row, do NOT load: it would update it (use test-and-restore instead: record the row, change one value, restore, compare).

## Step 2. Build the package (offline)
Columns of the global row (VERIFIED from the export header): VrmSystemOptions, CreatedFrom, ExchangeRateType, NumberOfProcessors, ProcessingUnitSize, RoundingRule, InvalidLineHandlingCode, ReferenceCurrencyCode, ReferenceExchangeRateDate, ReferenceExchangeRateType, EnableReferenceCurrencyFlag, DisableSourceExchangeFlag, the two translated exchange rate type columns and audit columns. Fill the audit columns from the export metadata (JBO-26041 lesson, GUESS here). Values are GUESS (not seen live): processors 1, processing unit size from Oracle's documentation, a rounding rule and invalid line handling code read from a working environment. Build the package with `build_csv_package.py --row` as in the sibling skills; do not run it on a shared environment.

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS --task-name "Manage System Options for Revenue Management"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Not run (see What it is). GUESS: a successful load reads `Business object: ... Completed successfully`.

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
Not run. The proof would be an export that lists the new row, compared with the empty first export.

## Rules and limits
1. **Why it was not tested:** the load creates the single, shared, undeletable global options row; it cannot be put back, and a wrong value changes how every revenue contract is processed.
2. **What would make it safe:** an environment we own (or the owner's approval to set the real values once), or an environment where the row already exists so test-and-restore applies.
3. Never send a row when the export already lists one.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
Not run.
