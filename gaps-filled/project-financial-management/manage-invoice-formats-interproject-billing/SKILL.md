---
skill_id: "gosaas.gap-fills.project-financial-management.manage-invoice-formats-interproject-billing"
name: "Manage Invoice Formats: Interproject Billing Formats (GoSaaS gap fill)"
description: "Add ONE new invoice format through FSCR's setup-task CSV export and import (rows written in full), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 11 (batch 22), 2026-12-08. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJB_MANAGE_INVOICE_FORMATS_FOR_INTERPROJECT_BILLING"
task_name: "Manage Invoice Formats: Interproject Billing Formats"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new invoice format. Plan as if it stays (this skill never deletes)."
---

# Manage Invoice Formats: Interproject Billing Formats (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-08) · **GUESS** = judgment, not tested.

## What it is and when to use
Invoice formats say how the lines of a project invoice are grouped and what each line shows. This task opens the invoice formats for **interproject billing** (invoices between projects of the same company); it uses the same invoice format object as Manage Invoice Formats. This skill adds a **new** invoice format with one grouping option and one detail line, written in full, through this task's code.
The export lists every invoice format. The tasks Manage Invoice Formats and Manage Invoice Formats: Interproject Billing Formats export the **same** files and rows (VERIFIED): run their tests one after the other.
Use this skill to add a **new** invoice format. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new invoice format name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; names of 15 to 17 characters VERIFIED)
START    = a start date in the export's format (YYYY/MM/DD), e.g. 2026/01/01
FTYPE    = the invoice format type, a code of the lookup `PJB_INVOICE_FORMAT_TYPE` (Step 2); VERIFIED: LABOR
GROUP    = the grouping option; VERIFIED for FTYPE LABOR: Expenditure Type
COLUMN   = the grouping column shown on the detail line; VERIFIED for GROUP Expenditure Type: Expenditure Type
```
Pick a NAME that does not exist yet (Step 1 says whether it is free). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls. Use bash (in zsh an unquoted variable holding two words stays one argument).
- **Never read the import log or the export metadata XML with cat, sed or grep**, and never list `import_result` with `ls`: the log holds the environment name and the submitting user name, and FSCR's output file names start with the environment name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- `compare_exports.py` prints, on its "added:" lines, the key of each added row for a file compared with `--key`, and the whole row (cut at 120 characters) for a file compared without one (VERIFIED); a whole row may hold an audit user name, so Step 5 filters these lines out. Never paste them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- A call "hangs" when it has not returned after 10 minutes (output goes to a file; exports and imports wait up to 500 seconds by design).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJB_MANAGE_INVOICE_FORMATS_FOR_INTERPROJECT_BILLING --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
None to create. Oracle needs, besides the format row (VERIFIED, one cause per refused try):
1. a **grouping option** in InvoiceGroupName: without it the row is refused with `PJB_INV_FMT_GRP_MND` "A valid grouping option is required";
2. at least one **detail row** (a column of the grouping, with start and end position): without it the row is refused with "You must enter a valid detail record for the selected invoice format".
`Expenditure Type` / `Expenditure Type` are VERIFIED for a LABOR format. Other grouping options and columns exist (GUESS: they are seeded grouping options per format type; not read: no REST resource or lookup was found for them). A refused row creates nothing (VERIFIED in the sister task Manage Invoice Formats, same files: its refused tries created nothing; this task's own test had no refused try).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJB_MANAGE_INVOICE_FORMATS_FOR_INTERPROJECT_BILLING --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/PJB_INVOICE_FORMAT.csv" Name "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJB_INVOICE_FORMAT.csv` (Name, InvoiceFormatType, StartDateActive, EndDateActive, CustomerInvoiceFlag, InternalInvoiceFlag, FixedFormatFlag, InvoiceGroupName) and `PJB_INVOICE_FORMAT_DETAIL.csv` (PJB_INVOICE_FORMAT.Name, StartPosition, EndPosition, InvoiceGroupColumnName, Text, RightJustifyFlag, ExcludeFlag). If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Read the format types (read only)
```bash
export PYTHONUTF8=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJB_INVOICE_FORMAT_TYPE/child/lookupCodes --query onlyData=true --query limit=500 --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output "<RUN>/lookup_PJB_INVOICE_FORMAT_TYPE.json"
<PY> -I -c "import json,sys; [print(i['LookupCode'], '=', i['Meaning'], i['EnabledFlag']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/lookup_PJB_INVOICE_FORMAT_TYPE.json"
```
The first command saves the codes of `PJB_INVOICE_FORMAT_TYPE` to a JSON file; the second prints them (code = meaning, enabled flag). VERIFIED: EVENTS, INVOICES, LABOR and NON LABOR were listed. Use `LABOR` with GROUP and COLUMN `Expenditure Type` (the tested combination).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --key PJB_INVOICE_FORMAT.csv=Name \
  --row "PJB_INVOICE_FORMAT.csv|Name=<NAME>|InvoiceFormatType=<FTYPE>|StartDateActive=<START>|CustomerInvoiceFlag=Y|InternalInvoiceFlag=N|FixedFormatFlag=N|InvoiceGroupName=<GROUP>" \
  --row "PJB_INVOICE_FORMAT_DETAIL.csv|PJB_INVOICE_FORMAT.Name=<NAME>|StartPosition=1|EndPosition=30|InvoiceGroupColumnName=<COLUMN>|RightJustifyFlag=N|ExcludeFlag=N"
```
Expect `PJB_INVOICE_FORMAT.csv: 1 row(s)` and `PJB_INVOICE_FORMAT_DETAIL.csv: 1 row(s)` and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged. CustomerInvoiceFlag Y, InternalInvoiceFlag N, FixedFormatFlag N; the detail line prints the grouping column in positions 1 to 30 (VERIFIED). The builder writes the export's headers with only the given columns filled and refuses a NAME that does not start with PREFIX or that is already in the export. These export files have no audit columns (VERIFIED).

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJB_MANAGE_INVOICE_FORMATS_FOR_INTERPROJECT_BILLING --task-name "Manage Invoice Formats: Interproject Billing Formats" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Invoice Format. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Project Invoice Format Detail. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED in the sister task Manage Invoice Formats, see Prerequisites), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJB_MANAGE_INVOICE_FORMATS_FOR_INTERPROJECT_BILLING --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJB_INVOICE_FORMAT.csv=Name | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJB_INVOICE_FORMAT.csv" Name "<NAME>" "InvoiceFormatType=<FTYPE>" "InvoiceGroupName=<GROUP>" "CustomerInvoiceFlag=Y"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJB_INVOICE_FORMAT_DETAIL.csv" PJB_INVOICE_FORMAT.Name "<NAME>" "InvoiceGroupColumnName=<COLUMN>" "StartPosition=1" "EndPosition=30"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem).
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run prints the row count, `(ok)` on every column line it checks and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was found for this object); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new invoice format that no contract or bill plan names changes nobody's invoices (GUESS).
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-08 (VERIFIED).

## Worked example (VERIFIED, 2026-12-08). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| New record | `FSCRT_AA_GF_IPF1`, type LABOR, grouping Expenditure Type, one detail line (Expenditure Type, positions 1 to 30) |
| Import | ProcessId 100004743602688: 2 objects, 1 row processed, 0 failed; IMPORT: PASS |
| Export after | format and detail rows added (1 each), removed 0, changed 0: RESULT: PASS; CHECK: PASS |
