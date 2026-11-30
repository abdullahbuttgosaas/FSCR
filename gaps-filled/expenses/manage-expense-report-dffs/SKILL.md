---
skill_id: "gosaas.gap-fills.expenses.manage-expense-report-dffs"
name: "Manage Descriptive Flexfields for Expense Reports (GoSaaS gap fill)"
description: "Add a NEW, DISABLED context with one text segment to an Expenses descriptive flexfield (task Manage Descriptive Flexfields for Expense Reports) through FSCR's setup-task CSV export and import, with the flexfield's parent row copied unchanged, then prove it with a second export and a REST read of the deployment status. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 02, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_DESCRIPTIVE_FLEXFIELDS_FOR_EXPENSE_REPORTS"
task_name: "Manage Descriptive Flexfields for Expense Reports"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one disabled context and one segment to an Expenses flexfield. A disabled context is not shown on any page. No deployment is run. There is no delete by CSV: plan as if it stays."
---

# Manage Descriptive Flexfields for Expense Reports (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
Descriptive flexfields add extra fields to Expenses pages. This task's export holds the Expenses flexfields that have user setup on the environment (VERIFIED on ours: `EXM_EXPENSE_REPORT_HEADER` "Expenses Report Header" and `EXM_CASH_ADVANCE` "Cash Advance"). Use this skill to **add a new context** (with one text segment) to one of them, **disabled**. A disabled context does not show on pages and needs no deployment (VERIFIED: `DeploymentStatus` stayed `DEPLOYED`).
Never send a changed parent, context or segment row: a re-import updates it for everyone.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
DFF    = the flexfield code, one listed in Step 1 (ours: EXM_EXPENSE_REPORT_HEADER)
CTX    = the new context code: PREFIX + short name, e.g. GAPFILL_AB_X1_CTX
SEG    = the new segment code: PREFIX + short name, max 30 characters, e.g. GAPFILL_AB_X1_SEG
COL    = the table column for the segment, e.g. ATTRIBUTE_CHAR2: a text column (ATTRIBUTE_CHARn) NOT used by a global segment of DFF (Step 1 lists them)
VS     = a text value set that exists, e.g. "Text 150" (Prerequisite 2 checks it)
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<DFF>`, `<CTX>` ... is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML. Existing contexts and segments may carry people's names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. No ZIP: run the export again into a NEW folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; `grep -o` on the ProcessId line is safe; never print `import.out` whole.
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if CTX is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: **never import again**; wait 2 minutes and go to Step 4.

## Sign-in
- Run FSCR scripts with their full path and `python -B`. Run `rest_call.py` **without** `-I` and pass the FSCR folder as `E:/...`.
- If a call says HTTP 401/403, or hangs with no output, stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. Note the flexfield's deployment status before (read only, VERIFIED):
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --no-open-browser --output "<RUN>/dff_before.json" > "<RUN>/dff_before.log" 2>&1; echo "rc=$?"
   python -I -c "import json,sys; print([(r['DescriptiveFlexfieldCode'],r['DeploymentStatus']) for r in json.load(open(sys.argv[1],encoding='utf-8'))['items']])" "<RUN>/dff_before.json"
   ```
   Ours: `[('EXM_EXPENSE_REPORT_HEADER', 'DEPLOYED')]`.
2. Check the value set VS exists (read only, VERIFIED):
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<VS>'" --query onlyData=true --query fields=ValueSetCode,ValidationType --no-open-browser --output "<RUN>/vs.json" > "<RUN>/vs.log" 2>&1; echo "rc=$?"
   python -I -c "import json,sys; print(json.load(open(sys.argv[1],encoding='utf-8'))['items'])" "<RUN>/vs.json"
   ```
   Ours: `[{'ValueSetCode': 'Text 150', 'ValidationType': 'FORMAT'}]`. An empty list: pick another text value set.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_DESCRIPTIVE_FLEXFIELDS_FOR_EXPENSE_REPORTS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,sys; print([(r['DescriptiveFlexfieldCode'],r['Name']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))])" "<RUN>/export_before/unz/FND_APP_DESCRIPTIVE_FLEXFIELD.csv"
python -I -c "import csv,sys; d,f=sys.argv[1],sys.argv[2]; K='FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode'; rd=lambda n: [r for r in csv.DictReader(open(d+'/'+n,encoding='utf-8-sig')) if r[K]==f]; print('contexts', [r['ContextCode'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv')]); print('global columns', [r['ColumnName'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv')]); print('context columns', sorted({r['ColumnName'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv')}))" "<RUN>/export_before/unz" <DFF>
```
Expect (VERIFIED): `ZIP written`; 13 CSV files + metadata; the flexfield list (ours: `EXM_CASH_ADVANCE`, `EXM_EXPENSE_REPORT_HEADER`). For `EXM_EXPENSE_REPORT_HEADER` ours printed `contexts []` before our test, `global columns ['ATTRIBUTE_CHAR1']`, `context columns []`. CTX must not be in `contexts`; COL must not be in `global columns`. Column names on these Expenses flexfields are `ATTRIBUTE_CHARn` style (VERIFIED), not `ATTRIBUTEn`. Contexts added by earlier tests show up in `contexts`: that is normal.

## Step 2. Build (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<GAPS>/expenses/scripts/dff_context_package.py" --export-dir export_before/unz --dff <DFF> --prefix <PREFIX> --context <CTX> --segment <SEG> --column <COL> --value-set "<VS>" --enabled N --out-dir pay --zip-name dff.zip
```
Success (VERIFIED): `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows`, `wrote pay\dff.zip`. The builder refuses codes without PREFIX, an existing context, a segment code over 30 characters and a column used by a global segment. The parent row must be in the ZIP: a child row is processed only with its parent in the same package (VERIFIED in Common Features).

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, DFF and CTX before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_DESCRIPTIVE_FLEXFIELDS_FOR_EXPENSE_REPORTS --task-name "Manage Descriptive Flexfields for Expense Reports" \
  --zip-file "<RUN>/pay/dff.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
`--zip-file` must be an absolute path. Keep the ProcessId. Success (VERIFIED): `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed` (parent + context + segment), three `Total Objects ...` lines (1, 1, 0) and `IMPORT: PASS`.

## Step 4. Read back (second export, compare, deployment status)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_DESCRIPTIVE_FLEXFIELDS_FOR_EXPENSE_REPORTS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key "FND_APP_DESCRIPTIVE_FLEXFIELD.csv=DescriptiveFlexfieldCode" \
  --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode" \
  --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=SegmentCode" \
  --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv=SegmentCode" \
  --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=<CTX>" \
  --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=<SEG>"
```
`RESULT: PASS` (VERIFIED) = context +1 (CTX) and segment +1 (SEG), the flexfield rows and global segment `changed 0`, nothing removed. Then run Prerequisite 1 again with `dff_after.json` / `dff_after.log` in place of `dff_before.*`: `DeploymentStatus` stays as before (VERIFIED: `DEPLOYED` before and after; no deploy step was needed or run).

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Descriptive Flexfields for Expense Reports**: open DFF, Manage Contexts: CTX is listed, not enabled. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. A test loads `--enabled N` only. Enabling a context (`Y`) and deploying the flexfield shows it on Expenses pages for everyone: only for an approved real change.
2. New contexts only: never send a changed parent, context or segment row. There is no delete by CSV.
3. Only flexfields in this task's export can be used; an Expenses flexfield with no user setup yet is not in the export (GUESS: it then needs its parent row read by REST, `--parent-json` of the builder; not tried here).
4. Tested with one text segment (display type from the builder, value set `Text 150`) on `EXM_EXPENSE_REPORT_HEADER`; other display types and `EXM_CASH_ADVANCE` are GUESS.
5. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | `EXM_EXPENSE_REPORT_HEADER` DEPLOYED; value set `Text 150` (FORMAT) exists |
| Export before | flexfields `EXM_CASH_ADVANCE`, `EXM_EXPENSE_REPORT_HEADER`; header: contexts [], global column `ATTRIBUTE_CHAR1` |
| Import | context `GAPFILL_AB_E2_CTX1` (disabled) + segment `GAPFILL_AB_E2_SEG1` on `ATTRIBUTE_CHAR2`: ProcessId 100004743491469; 3 processed, 0 failed |
| Export after | contexts 1 -> 2, segments 2 -> 3, flexfields 2 -> 2 changed 0, global segment changed 0: PASS |
| REST after | `DeploymentStatus` DEPLOYED (unchanged) |
