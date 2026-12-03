---
skill_id: "gosaas.gap-fills.project-financial-management.manage-event-types"
name: "Manage Event Types (GoSaaS gap fill)"
description: "Add ONE new project event type (billing and revenue event classification) through FSCR's setup-task CSV export and import, with rows written in full and the revenue category read live by REST, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 4 (batch 08), 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_EVENT_TYPES"
task_name: "Manage Event Types"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new event type. Plan as if it stays (this skill never deletes)."
---

# Manage Event Types (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
An event type classifies project billing and revenue events (for example milestones). It says whether events of the type create invoices, revenue or both, and its revenue category. The export has 3 files (VERIFIED): `PJF_PROJECT_EVENT_TYPE.csv`, `PJF_PROJECT_EVENT_TYPE_TRANSLATION.csv` and `PJF_PROJECT_EVENT_TYPE_TAX_CODE.csv` (output tax classification per business unit, optional).
Use this skill to add a **new** event type. Do not use it to change, end-date or delete an existing one: a row with an existing name would update it.

## Placeholders
```text
FSCR    = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS    = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PY      = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX  = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME    = the new event type name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS: 30 keeps it short)
DESC    = a short description. Default: "GoSaaS gap fill test event type"
START   = start date, YYYY/MM/DD (e.g. 2026/01/01)
REVCAT  = a revenue category code, read live in Step 2 (e.g. ORA_OTHER)
```
Pick a NAME that does not exist yet (Step 1 lists the existing ones). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls.
- **Never read the import log or the export metadata XML with cat, sed or grep**: they hold the environment name and the submitting user name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `compare_exports.py` prints the whole row as the key for files without a `--key`. Do not paste its "added:" lines into reports: some rows carry an audit user name. Report the counts and `RESULT:` only.
- FSCR's export and import file names start with the environment name; never copy them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_EVENT_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test.

## Sign-in
- Run FSCR scripts with their full path and `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`).
- On HTTP 401/403, or a call that hangs with no output, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **A revenue category** (`RevenueCategoryCode`): an enabled code of the lookup type `PJF_REVENUE_CATEGORY`, read live in Step 2. A new one can be made with `../manage-revenue-categories/SKILL.md`; none is needed when a seeded one (e.g. ORA_OTHER) is enabled (VERIFIED).
Nothing else: the event type is a stand-alone record; the tax-code file stays empty.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_EVENT_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; [print(r[sys.argv[2]]) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/PJF_PROJECT_EVENT_TYPE.csv" EventTypeName
```
Expect 4 files: the metadata XML and the 3 CSV files. Seeded event types are not in the export (VERIFIED), so the rows are written in full in Step 3. On a clean environment all 3 CSV files hold 0 rows (VERIFIED); on a shared environment the type and translation files already list event types created by earlier imports, for example earlier FSCRT_ test types such as the worked example's (VERIFIED: 1 row each in a re-test). Both are normal. The last command prints the existing event type names; NAME must not be among them.

## Step 2. Read the revenue categories by REST (read only)
```bash
export PYTHONUTF8=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJF_REVENUE_CATEGORY/child/lookupCodes \
  --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/revcat.json"; echo "rc=$?"
<PY> -I -c "import json,sys; d=json.load(open(sys.argv[1])); [print(i['LookupCode'], i['EnabledFlag']) for i in d['items']]" "<RUN>/revcat.json"
```
Pick REVCAT = a code with `Y` (VERIFIED: ORA_OTHER, ORA_FEE and others were enabled). There is no REST resource for event types (VERIFIED: `projectEventTypes` gave HTTP 404); the export is the read-back.

## Step 3. Build the package (rows written in full)
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key PJF_PROJECT_EVENT_TYPE.csv=EventTypeName \
  --row "PJF_PROJECT_EVENT_TYPE.csv|EventTypeName=<NAME>|Description=<DESC>|StartDateActive=<START>|InvoiceFlag=Y|RevenueFlag=Y|RevenueCategoryCode=<REVCAT>|PredefinedFlag=N|ReclassifyFlag=N|AllowAdjustmentFlag=Y|MigrationFlag=N|AllowItemFlag=N|PrepaymentRequest=N|PrepaymentApplication=N" \
  --row "PJF_PROJECT_EVENT_TYPE_TRANSLATION.csv|PJF_PROJECT_EVENT_TYPE.EventTypeName=<NAME>|EventTypeName=<NAME>|Description=<DESC>|Language=US|SourceLang=US"
```
Expect `PJF_PROJECT_EVENT_TYPE.csv: 1 row(s)`, `PJF_PROJECT_EVENT_TYPE_TRANSLATION.csv: 1 row(s)`, `PJF_PROJECT_EVENT_TYPE_TAX_CODE.csv` with the header only, and the ZIP path (VERIFIED). Flags: `InvoiceFlag`/`RevenueFlag` Y = events create both invoice and revenue (VERIFIED accepted); `PredefinedFlag` N (only Oracle's own types are predefined; GUESS); the prepayment and item flags N. Keep the length of NAME at most 30 (GUESS). Leave the Attribute columns and the end date empty. The builder refuses a NAME without PREFIX or already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_EVENT_TYPES --task-name "Manage Event Types" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Event Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Project Event Type Tax Code. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_EVENT_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key PJF_PROJECT_EVENT_TYPE.csv=EventTypeName --expect PJF_PROJECT_EVENT_TYPE.csv=<NAME> | grep -v "^   added:"
```
`RESULT: PASS` = nothing removed or changed in any file, and NAME is among the added rows of `PJF_PROJECT_EVENT_TYPE.csv` (VERIFIED). Expect the event type and its translation added (VERIFIED: added 1 and 1). The export lists only event types created by import, so the before-count is 0 on a clean environment and grows with each run (VERIFIED).

## Rules and limits
1. New records only; never send an existing name and never import a full export.
2. Keep every file of the export in the package; the metadata XML unchanged.
3. Use only an enabled revenue category read live (Step 2); never copy a code from this file without checking it.
4. Test event types stay (no delete). An end date can retire one later (GUESS, not tested).
Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 0 rows in all 3 files |
| REVCAT | ORA_OTHER (enabled, read live) |
| New event type | `FSCRT_AA_GF_EV1`, start 2026/01/01, invoice Y, revenue Y |
| Import | ProcessId 100004743531526: 2 objects processed, 0 failed, IMPORT PASS |
| Export after + compare | type added 1, translation added 1; removed 0, changed 0: RESULT PASS |
