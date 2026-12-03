---
skill_id: "gosaas.gap-fills.project-financial-management.manage-project-types-capitalization-options"
name: "Manage Project Types: Capitalization Options (GoSaaS gap fill)"
description: "Add ONE new project type through FSCR's setup-task CSV export and import (round-trip copy of a working record), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 6 (batch 11), 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES"
task_name: "Manage Project Types: Capitalization Options"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new project type. Plan as if it stays (this skill never deletes)."
---

# Manage Project Types: Capitalization Options (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
This task sets a project type's **Capitalization** options. This skill adds a **new** capital project type (`EnableCapitalizationFlag = Y`, asset line grouping method and cost type set) by copying a plain project type (round trip) under a new name.
The tasks Manage Project Types: Billing Indicator, Burdening Options and Capitalization Options use the **same** package and export scope (every project type is listed in all three, VERIFIED): run their tests one after the other.
Use this skill to add a **new** project type. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new project type name: PREFIX + short name, upper case letters, digits and _ ; at most 20 characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test project type"
START    = a start date in the export's format, e.g. 2026/01/01
SOURCE   = the name of a working record of the export to copy (Step 2)
GROUPING = an asset line grouping method code (lookup PJC_CIP_GROUPING_METHOD, e.g. ALL)
COSTTYPE = R (Raw). Use R with this skill: B (Burdened) is refused unless burdened cost accounting journals are enabled, which a plain SOURCE does not have (VERIFIED)
```
Pick a NAME that does not exist yet (Step 1 says whether it is free). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls. Use bash (in zsh an unquoted variable holding two words stays one argument).
- **Never read the import log or the export metadata XML with cat, sed or grep**, and never list `import_result` with `ls`: the log holds the environment name and the submitting user name, and FSCR's output file names start with the environment name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); Step 5 filters them out. Never paste them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- A call "hangs" when it has not returned after 10 minutes (output goes to a file; exports and imports wait up to 500 seconds by design).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test (audit columns empty were accepted).

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **A plain project type in set COMMON** to copy (SOURCE).
2. **An asset line grouping method** (`CipGroupingMethodCode`, lookup `PJC_CIP_GROUPING_METHOD`) and **a capital cost type** (`CapitalCostTypeCode`, lookup `PJC_CAPITAL_COST_TYPE`), read live in Step 2. Without them Oracle refuses the row: `PJF_SETUP_GRP_METHOD_MISSING: Select an asset line grouping method`, then `PJF_SETUP_COST_TYPE_MISS: Select a cost type` (VERIFIED).
3. **Cost type R (Raw)**. With COSTTYPE B and a plain SOURCE Oracle refuses the row with an empty message code and the text `The option to create burdened cost accounting journals must be enabled when the capitalization option construction in progress cost type is burdened` (VERIFIED, fresh test 2026-12-03). B needs the project type's burdening and burdened-cost journal options, which need a burden schedule (not covered here; GUESS).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/PJF_PROJECT_TYPE.csv" ProjectType "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `PJF_PROJECT_TYPE.csv` (ProjectType, EnableCapitalizationFlag, CapitalCostTypeCode, CipGroupingMethodCode, InterfaceCompleteAssetFlag, AssetAllocationMethod, SetCode ...), `PJF_CLASS_CATEGORY.csv` and `PJF_PROJECT_TYPE_TRANSLATION.csv`. If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Choose SOURCE (read only)
SOURCE = a project type with SetCode `COMMON` and EnableBillingFlag, EnableCapitalizationFlag and BurdenCostFlag all N. Its class-category rows are dropped.
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv; cols=sys.argv[2].split(); [print(' | '.join(r.get(c,'') for c in cols)) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/PJF_PROJECT_TYPE.csv" "ProjectType SetCode EnableBillingFlag EnableCapitalizationFlag BurdenCostFlag"
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJC_CIP_GROUPING_METHOD/child/lookupCodes --query onlyData=true --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output "<RUN>/lookup_PJC_CIP_GROUPING_METHOD.json"
<PY> -I -c "import json,sys; [print(i['LookupCode'], '=', i['Meaning'], i['EnabledFlag']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/lookup_PJC_CIP_GROUPING_METHOD.json"
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJC_CAPITAL_COST_TYPE/child/lookupCodes --query onlyData=true --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output "<RUN>/lookup_PJC_CAPITAL_COST_TYPE.json"
<PY> -I -c "import json,sys; [print(i['LookupCode'], '=', i['Meaning'], i['EnabledFlag']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/lookup_PJC_CAPITAL_COST_TYPE.json"
```
The first command prints one line per record (ProjectType, SetCode, EnableBillingFlag, EnableCapitalizationFlag, BurdenCostFlag); pick SOURCE by the rule above. Each `rest_call.py` command saves a lookup to a JSON file and the command after it prints its codes (code = meaning, enabled flag); use an enabled code (VERIFIED: the codes of the worked example were listed).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --top PJF_PROJECT_TYPE.csv --key ProjectType --source "<SOURCE>" --new "<NAME>" --max-len 20 \
  --set "PJF_PROJECT_TYPE.csv:EnableCapitalizationFlag=Y" \
  --set "PJF_PROJECT_TYPE.csv:CipGroupingMethodCode=<GROUPING>" \
  --set "PJF_PROJECT_TYPE.csv:CapitalCostTypeCode=<COSTTYPE>" \
  --set "PJF_PROJECT_TYPE.csv:StartDateActive=<START>" \
  --set "*:Description=<DESC>" \
  --drop-child PJF_CLASS_CATEGORY.csv
```
Expect `PJF_PROJECT_TYPE.csv: 1 row(s)`, `PJF_CLASS_CATEGORY.csv: 0 row(s)` and `PJF_PROJECT_TYPE_TRANSLATION.csv: 1 row(s)` and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged and the audit columns are left empty (VERIFIED: Oracle accepts them empty). The builder copies SOURCE's top row and every child row that points to it, puts NAME in the key columns, applies the `--set` values, drops the listed child files' rows, and refuses a NAME without PREFIX, longer than 20, or already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES --task-name "Manage Project Types: Capitalization Options" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Project Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message (the known causes are listed under Prerequisites); a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_PROJECT_TYPE.csv=ProjectType | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/PJF_PROJECT_TYPE.csv" ProjectType "<NAME>" "EnableCapitalizationFlag=Y" "CipGroupingMethodCode=<GROUPING>" "CapitalCostTypeCode=<COSTTYPE>"
```
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run shows `(ok)` on every column line and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new project type that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-03 (VERIFIED).

## Worked example (VERIFIED, 2026-12-03). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| SOURCE | a plain project type in set COMMON |
| New record | `FSCRT_AA_GF_PTC3`, grouping method ALL, cost type R |
| Import | ProcessId 100004744523321: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
| Earlier tries (same day) | `FSCRT_AA_GF_PTC1` (ProcessId 100004744522723): `PJF_SETUP_GRP_METHOD_MISSING`; `FSCRT_AA_GF_PTC2` (100004744523292, grouping ALL): `PJF_SETUP_COST_TYPE_MISS`. Both refused, nothing created (export compare added 0) |
