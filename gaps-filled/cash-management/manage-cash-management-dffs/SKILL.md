---
skill_id: "gosaas.gap-fills.cash-management.manage-cash-management-dffs"
name: "Manage Cash Management Descriptive Flexfields (GoSaaS gap fill)"
description: "Add a NEW, DISABLED context with one text segment to a Cash Management descriptive flexfield (task Manage Cash Management Descriptive Flexfields) through FSCR's setup-task CSV export and import, with the parent row read by REST, then prove it with a second export and the deployment status. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 02, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_CASH_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS"
task_name: "Manage Cash Management Descriptive Flexfields"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one disabled context and one segment to a Cash Management flexfield. A disabled context is shown on no page. No deployment is run. No delete by CSV."
---

# Manage Cash Management Descriptive Flexfields (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
Cash Management has 4 descriptive flexfields (VERIFIED by REST: `CE_BANK_ACCOUNTS`, `CE_EXTERNAL_TRANSACTIONS`, `CE_STATEMENT_HEADERS`, `CE_STATEMENT_LINES`, all DEPLOYED). A context adds extra fields for records of one kind. This skill adds **one new DISABLED context with one text segment** to one flexfield. A disabled context is shown on no page, and no deployment is run, so users see no change.
Never send an existing context (update) and never use a column that a global segment uses. Read-back: a second export and REST `descriptiveFlexfields` (deployment status unchanged).

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
DFF  = one Cash Management flexfield code from Prerequisite 1 (ours: CE_EXTERNAL_TRANSACTIONS)
CTX  = the new context code: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_CX1
SEG  = the new segment code: PREFIX + short name, at most 30 characters, e.g. GAPFILL_AB_SG1
COL  = a text column of the flexfield's table not used by a global segment (Step 1 lists them), e.g. ATTRIBUTE15 (CE tables use ATTRIBUTE1 to ATTRIBUTE15: GUESS from the table docs; ATTRIBUTE15 VERIFIED accepted)
VS   = a text value set that exists, e.g. "Text 150" (VERIFIED accepted)
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if NAME is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_CASH_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. List the flexfields and read the parent row of DFF (the builder needs it when the export has no row for DFF):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/descriptiveFlexfields" \
  --query "q=DescriptiveFlexfieldCode LIKE 'CE%'" --query onlyData=true --query limit=100 --no-open-browser --timeout 120 --output "<RUN>/dffs.json"
python -I -c "import json,sys; [print(i['DescriptiveFlexfieldCode'], '|', i['Name'], '|', i['DeploymentStatus']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/dffs.json"
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/descriptiveFlexfields" \
  --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/dff_before.json"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print(d['count'], 'row(s)', [i['DeploymentStatus'] for i in d['items']])" "<RUN>/dff_before.json"
```
Expect `1 row(s) ['DEPLOYED']` (VERIFIED). Write the status down; Step 4 proves it did not change.
`rest_call.py` prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line (never the server address or a token); read the JSON only through the filter shown.

## Step 1. Read-only export (contexts and global columns of DFF)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,sys; d,f=sys.argv[1],sys.argv[2]; K='FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode'; rd=lambda n: [r for r in csv.DictReader(open(d+'/'+n,encoding='utf-8-sig')) if r[K]==f]; print('contexts', [r['ContextCode'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv')]); print('global columns', [r['ColumnName'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv')])" "<RUN>/export_before/unz" <DFF>
```
Expect (VERIFIED): `ZIP written`; 13 CSV files + metadata. **Case A** `contexts []`: nobody added a context to any Cash Management flexfield yet (the export is header only; VERIFIED before our test). **Case B** contexts listed: once a context exists (an earlier test too, such as the worked example's), the export lists the flexfield with all its contexts. CTX must not be among them and COL must not be in `global columns`.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<GAPS>/cash-management/scripts/dff_context_package.py" --export-dir export_before/unz --dff <DFF> --parent-json dff_before.json \
  --prefix <PREFIX> --context <CTX> --segment <SEG> --column <COL> --value-set "<VS>" --enabled N --out-dir payload --zip-name dff.zip
```
Expect (VERIFIED): (Case A only) `parent row of <DFF> taken from dff_before.json (REST read)`, then `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows`, `wrote payload\dff.zip`. In Case B the parent comes from the export and the `taken from` line does not appear. The builder refuses codes without PREFIX, an existing context, a segment code over 30 characters and a column used by a global segment.

## Step 3. Import
Approval: the person must approve the environment, the task, DFF, CTX and SEG before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS --task-name "Manage Cash Management Descriptive Flexfields" \
  --zip-file "<RUN>/payload/dff.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export, compare, deployment status)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FND_APP_DESCRIPTIVE_FLEXFIELD.csv=DescriptiveFlexfieldCode --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=SegmentCode --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv=SegmentCode \
  --expect ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=<CTX> --expect ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=<SEG>
```
`RESULT: PASS` (VERIFIED) = context file added CTX, segment file added SEG, removed 0 and changed 0 everywhere. In Case A the parent row (`FND_APP_DESCRIPTIVE_FLEXFIELD.csv` added DFF) and Oracle's context-segment row (`ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv`, `ATTRIBUTE_CATEGORY`) also show as added: that is the flexfield now appearing in the export, not a change (VERIFIED). Check CTX is disabled:
```bash
python -I -c "import csv,sys; [print(r['ContextCode'], 'EnabledFlag', r['EnabledFlag']) for r in csv.DictReader(open(sys.argv[1]+'/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv',encoding='utf-8-sig')) if r['ContextCode']==sys.argv[2]]" "<RUN>/export_after/unz" <CTX>
```
Expect `<CTX> EnabledFlag N`. Then repeat Prerequisite 1's single-flexfield read into `dff_after.json`: `DeploymentStatus` must be the same as before (VERIFIED: DEPLOYED, unchanged).

## Rules and limits
1. Disabled contexts only; never enable or deploy a test context, never change global segments.
2. Test contexts stay (no CSV delete).
3. Tested on one environment, release 26D, flexfield CE_EXTERNAL_TRANSACTIONS.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisite 1 | 4 CE flexfields, all DEPLOYED |
| Export before | Case A: contexts [] |
| New context | `GAPFILL_AB_C2_CX1` (disabled) with segment `GAPFILL_AB_C2_SG1` on ATTRIBUTE15, value set "Text 150", on CE_EXTERNAL_TRANSACTIONS |
| Import | ProcessId 100004743505716: 3 rows processed, 0 failed |
| Export after | context, segment, parent and context-segment rows added; RESULT: PASS; EnabledFlag N; DeploymentStatus DEPLOYED (unchanged) |
