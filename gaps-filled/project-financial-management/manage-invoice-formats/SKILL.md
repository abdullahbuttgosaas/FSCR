---
skill_id: "gosaas.gap-fills.project-financial-management.manage-invoice-formats"
name: "Manage Invoice Formats (GoSaaS gap fill)"
description: "Add ONE new invoice format through FSCR's setup-task CSV export and import (rows written in full). NOT WORKING YET: needs one screen-made example (see Next step). New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 7 (AB), 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJB_MANAGE_INVOICE_FORMATS"
task_name: "Manage Invoice Formats"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new record. Plan as if it stays (this skill never deletes)."
---

# Manage Invoice Formats (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
An invoice format says how invoice lines are grouped and printed (types EVENTS, INVOICES, LABOR, NON LABOR). The export is empty on a clean environment, so the rows must be written in full. **This skill does not complete yet**: four tries were refused, the cause is written below.
Do not use it to change, end-date or delete an existing record: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new format name: PREFIX + short name, at most 30 characters
START    = a start date, e.g. 2026/01/01
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (Windows Git Bash; write paths as `E:/...`, never `/e/...`). Shell variables do not survive between tool calls. Use bash.
- **Never print the import log, the export metadata XML or FSCR's `*.out` files whole** (they hold the environment name and the submitting user name). Read the import log only with `read_import_log.py` (Step 4). FSCR's output file names start with the environment name: never copy them into a report.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); the steps filter them out with `grep -v "^   added:"`.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- A call "hangs" when it has not returned after 10 minutes; exports and imports wait up to 400 seconds by design.
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run the read-back step, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again.
- Build the ZIP from the export of THIS task. A ZIP built from the export of a sister task is refused with HTTP 400 (VERIFIED), because the metadata inside names the task.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser > "<RUN>/login.log" 2>&1`. Port 8765 must be free. The person finishes the browser page. Never print `login.log` (it holds the sign-in address).
- Never print tokens, the server address or user names.

## Prerequisites
1. **A valid grouping option** (`InvoiceGroupName`). Not readable by REST or lookup (VERIFIED: no REST resource, no lookup). One value was ACCEPTED by Oracle: `Contract Line Project/Task, Person` for type `LABOR` (VERIFIED, try 3); it comes from an Oracle community post, so other environments may use other names (GUESS).
2. **A valid detail row** and its column names (`InvoiceGroupColumnName`): unknown (see Next step).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJB_MANAGE_INVOICE_FORMATS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
VERIFIED files: `PJB_INVOICE_FORMAT.csv` (Name, InvoiceFormatType, StartDateActive, EndDateActive, CustomerInvoiceFlag, InternalInvoiceFlag, FixedFormatFlag, InvoiceGroupName) and `PJB_INVOICE_FORMAT_DETAIL.csv` (StartPosition, EndPosition, InvoiceGroupColumnName, Text, RightJustifyFlag, ExcludeFlag); 0 rows on a clean environment. Type codes (lookup `PJB_INVOICE_FORMAT_TYPE`, VERIFIED): EVENTS, INVOICES, LABOR, NON LABOR.

## Step 2. Build the package (this is where the tries stopped)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix "<PREFIX>" \
  --key PJB_INVOICE_FORMAT.csv=Name \
  --row "PJB_INVOICE_FORMAT.csv|Name=<NAME>|InvoiceFormatType=LABOR|StartDateActive=<START>|CustomerInvoiceFlag=Y|InternalInvoiceFlag=N|FixedFormatFlag=N|InvoiceGroupName=<GROUP>" \
  --row "PJB_INVOICE_FORMAT_DETAIL.csv|PJB_INVOICE_FORMAT.Name=<NAME>|StartPosition=1|EndPosition=30|Text=<TEXT>|RightJustifyFlag=N|ExcludeFlag=N"
```
Then import (Step 3) and read back by a second export (Step 4), exactly as in the sister skills of this module (`manage-billing-cycles` shows the pattern). **VERIFIED outcomes of the tries**, all refused with nothing created:
| Try | Row | Oracle answer | ProcessId |
|---|---|---|---|
| 1 | LABOR, no group | `PJB_INV_FMT_GRP_MND: A valid grouping option is required` | 100004743571887 |
| 2 | INVOICES, no group | same | 100004743573292 |
| 3 | LABOR + group `Contract Line Project/Task, Person` | group accepted; `You must enter a valid detail record for the selected invoice format` | 100004744542303 |
| 4 | try 3 + one detail row (positions 1 to 30, Text) | `JBO-29000` / `JBO-25009` Java exception (GUESS: the detail row lacks a valid `InvoiceGroupColumnName`) | 100004743573322 |

## Step 3 and 4. Import and read back
Use the import block of `manage-billing-cycles` with `--task-code PJB_MANAGE_INVOICE_FORMATS --task-name "Manage Invoice Formats"`, then a second export, `compare_exports.py --key PJB_INVOICE_FORMAT.csv=Name` and `row_check.py` (not tested: no try passed).

## Next step (what would finish this task)
Make ONE invoice format on the Oracle page (Setup and Maintenance > Manage Invoice Formats, any grouping option, one detail line), export this task (`--data`), and copy the group and detail row values of that record into a new PREFIX row (round trip: copy the row, change only the name). That gives the valid `InvoiceGroupName` and `InvoiceGroupColumnName` values. Then update this skill and test it.

## Rules and limits
1. New records only. 2. Nothing was created by the four tries (each refused; nothing changed). 3. Status failed, release 11.13.26.10.0, 2026-12-05.
