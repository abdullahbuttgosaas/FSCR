---
skill_id: "gosaas.gap-fills.revenue-management.manage-performance-obligation-templates"
name: "Manage Performance Obligation Templates (GoSaaS gap fill)"
description: "Create ONE new performance obligation template through FSCR's setup-task CSV export and import. NOT WORKING YET: the first try is documented, the missing values are named. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 05, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES"
task_name: "Manage Performance Obligation Templates"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. Nothing was created in our tries (the insert was refused). No delete by CSV."
---

# Manage Performance Obligation Templates (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
A performance obligation template defines a standard obligation (satisfaction method, allocation basis, classification) that Revenue Management applies to matching items. **STATUS: FAILED, 3 tries (2026-12-03).** The task export is EMPTY on our environment, so there was no working row to copy, and Oracle's refusal names no column. This file records the route, the tries and the next step so the work can continue.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new template name: PREFIX + short upper-case suffix
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
A working template row to copy (see Rules, next step): none exists on our environment.

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_VRM_PERFORMANCE_OBLIGATION_TEMPLATE.csv` (47 columns), `ORA_VRM_PERFORMANCE_OBLIGATION_TEMPLATE_ASSIGNMENT.csv` (44) and `ORA_REVENUE_MANAGEMENT_PERFORMANCE_OBLIGATION_TEMPLATE_TRANSLATION.csv` (8), all with 0 rows. The export takes long: polling may time out (`The read operation timed out`); the export process still finishes: fetch it with `get_setup_task_csv_export_result.py --task-code ... --process-id <ID> --wait-seconds 200 --token-cache auto --no-open-browser --output <RUN>/x.zip` (VERIFIED).

## Step 2. Build the package (offline)
Columns of the template file (VERIFIED from the export header): Name, Priority, CreatedFrom, Description, SatisfactionMethod, InuseFlag, DerivePdcFlag, EnabledFlag, ResidualApproachFlag, AllocBasis, ObjectVersionNumber, ClassificationCode, ExemptFromAllocationFlag, StartDateActive, EndDateActive, audit and attribute columns. Try 1 sent Name, Priority 61, Description, the flags N and StartDateActive `2026/12/03`: refused `FND_CMN_CMPLT_FLDS` (You must complete the required fields; names no column). Try 2 added `SatisfactionMethod=POINT_IN_TIME` (a GUESS value): the required-fields check passed but the insert into `VRM_PERF_OBLIG_TEMPLATES_B` failed with `JBO-26041` (no database error text in the log). Try 3 added CreatedBy and LastUpdatedBy from the export metadata (lesson of other tasks): same `JBO-26041`.

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES --task-name "Manage Performance Obligation Templates"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Not reached. Three imports, all `Completed with errors`, nothing created (REST has no resource; the compare was not needed because every object failed).

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
Not reached.

## Rules and limits
1. **Cause (proven as far as possible):** the insert is refused by the database although the required-fields check passes after `SatisfactionMethod` is given. The lookups behind `SatisfactionMethod`, `AllocBasis` and `ClassificationCode` (Oracle docs name `ORA_VRM_SATISFACTION_METHOD`, `ORA_VRM_ALLOC_BASIS`, `ORA_VRM_OBLIG_CLASSIF_CODE`) cannot be read by REST (`standardLookups` lists only 4 Revenue Management types, `commonLookups` none; the child `lookupCodes` of the three names gave no result), so valid codes are unknown. Our guessed code and blank AllocBasis / ClassificationCode / CreatedFrom are the likely cause (GUESS).
2. **Next step:** make ONE template on the Manage Performance Obligation Templates page, export the task, and copy that row's values (satisfaction method, allocation basis, classification, created-from) into a new row under a new PREFIX name and priority; then test and complete this skill.
3. Never send a row that names an existing template.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Export before | 3 files, 0 rows |
| Try 1 | ProcessId 100004744535792: FND_CMN_CMPLT_FLDS |
| Try 2 | ProcessId 100004744540055: JBO-26041 |
| Try 3 | ProcessId 100004744535806: JBO-26041 |
