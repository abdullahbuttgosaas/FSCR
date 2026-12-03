---
skill_id: "gosaas.gap-fills.revenue-management.manage-standalone-selling-price-profiles"
name: "Manage Standalone Selling Price Profiles (GoSaaS gap fill)"
description: "Create ONE new standalone selling price profile through FSCR's setup-task CSV export and import. NOT WORKING YET: the tries are documented, the missing values are named. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 05, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES"
task_name: "Manage Standalone Selling Price Profiles"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. Nothing was created in our tries (the rows were refused). No delete by CSV."
---

# Manage Standalone Selling Price Profiles (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
A standalone selling price profile says how Revenue Management derives a fair market value (price type, time span, tolerance). **STATUS: FAILED, 3 tries (2026-12-03).** The task export is EMPTY on our environment (no row to copy) and Oracle's refusal does not name the missing field.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new profile name: PREFIX + short upper-case suffix
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
A working profile row to copy: none exists on our environment.

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_VRM_FAIR_MARKET_VALUE_TEMPLATE.csv` (55 columns), `..._TEMPLATE_ASSIGN.csv` (54), `..._TEMPLATE_TRANSLATION.csv` (5) and `ORA_VRM_FAIR_MV_TEMPLATE_PRICE_ASSIGNMENT.csv` (44), all with 0 rows.

## Step 2. Build the package (offline)
Columns of the profile file (VERIFIED from the export header): Name, DataSelectionTimeSpan, Description, DupAssignmentItemName, DupAssignmentTemplateName, ElementType, FmvPriceType, FmvRepresentationType, FmvToleranceCode, IncludeCurrentPeriods, MinimumLineCount, TolerancePctRangeHigh, TolerancePctRangeLow, ToleranceRangeCoverage, TolrForComplianceFlag, UseToleranceForCompliance, ApplicationId, KeyFlexfieldCode, StructureInstanceCode, DimensionName, AboveRangeSspRuleCode, BelowRangeSspRuleCode, InRangeSspRuleCode, SspRangeTolerancePercent, audit and attribute columns. Try 1: Name and Description only (audit columns from the export metadata). Try 2: plus DataSelectionTimeSpan 12, MinimumLineCount 1, IncludeCurrentPeriods N, FmvPriceType `MEDIAN`, FmvRepresentationType `POINT`, ElementType `ITEM`, the compliance flags N (all GUESS codes). Try 3: plus tolerance values and rule codes `PERCENT`, `ALL`, `MEDIAN` (GUESS). Every try was refused with the same row error `FND_CMN_ENTR_VLUE` (You must enter a value), naming no column.

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES --task-name "Manage Standalone Selling Price Profiles"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Not reached. Three imports, all `Completed with errors`, nothing created.

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
Not reached.

## Rules and limits
1. **Cause (as far as proven):** one or more required, lookup-backed columns are missing or hold invalid codes; Oracle's message does not name them, the lookups cannot be read by REST (same finding as the performance obligation templates skill), and the export has no row to copy (GUESS for which columns).
2. **Next step:** make ONE profile on the Manage Standalone Selling Price Profiles page, export the task, copy that row's values into a new row under a new PREFIX name, then test and complete this skill.
3. Never send a row that names an existing profile.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Export before | 4 files, 0 rows |
| Try 1 | ProcessId 100004744539365: FND_CMN_ENTR_VLUE |
| Try 2 | ProcessId 100004744540131: FND_CMN_ENTR_VLUE |
| Try 3 | ProcessId 100004743566268: FND_CMN_ENTR_VLUE |
