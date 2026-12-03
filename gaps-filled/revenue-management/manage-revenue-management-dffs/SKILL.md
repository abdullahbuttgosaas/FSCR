---
skill_id: "gosaas.gap-fills.revenue-management.manage-revenue-management-dffs"
name: "Manage Revenue Management Descriptive Flexfields: add a new context with one segment to a Revenue Management flexfield by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new DISABLED context with ONE text segment to the Revenue Management flexfield (code starts `VRM_`, for example `VRM_MEA_THRESHOLD_AMTS`) through the task's FSM CSV import; the parent row is read live by REST and sent unchanged. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 01, 2026-12-03. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Revenue Management)"
task_code: "ORA_VRM_MANAGE_REVENUE_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS"
task_name: "Manage Revenue Management Descriptive Flexfields"
dataloader_import_mode: "FSM"
type: "import"
execution_mode: "hybrid"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas revenue-management/scripts (dff_context_package.py, check_dff_rows.py, compare_fsm_exports_cf.py, rest_call.py)"
side_effects:
  - "Step 3 adds a context and a segment to a Revenue Management flexfield (code starts VRM_). An ENABLED context appears in that flexfield's context list; a test uses EnabledFlag N. The parent row is sent unchanged."
---

# Manage Revenue Management Descriptive Flexfields (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). Same package and builder as the GoSaaS skills `manage-applcore-dffs` and `manage-resource-note-dffs` (Common Features); read FSCR's DFF skill (`core/fusion-api/apps-common/descriptive-flexfields`) for real designs. Runs FSCR's scripts in place, edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-03) · **GUESS** = not run live.

## What it is and when to use
Revenue Management screens (contracts, source documents, performance obligations, standalone selling price profiles, item groups, system options and others) are extended with descriptive flexfields whose codes start with `VRM_` (application 10455; VERIFIED by REST: 43 flexfields). This task's export lists a flexfield only after it has at least one user context (VERIFIED: header only, 0 rows in all 13 files, before our test). The package (VERIFIED, 13 files) is the standard flexfield package: parent `FND_APP_DESCRIPTIVE_FLEXFIELD.csv`, contexts `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv`, context-sensitive segments `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv`, and others. While the export has no row for your flexfield, the parent row must be read by REST (Prerequisite 1).
Use it to add a context with a field. **For a test**, the context is disabled (`EnabledFlag N`): it exists but no page offers it.

## Placeholders
```text
FSCR  = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS  = the gaps-filled folder (holds revenue-management\)
H     = <GAPS>/revenue-management/scripts   (dff_context_package.py builder, check_dff_rows.py check)
CMP   = <GAPS>/revenue-management/scripts/compare_fsm_exports_cf.py
W     = <GAPS>/revenue-management/scripts/rest_call.py
RUN   = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path)
PREFIX= your test prefix, e.g. GAPFILL_XX_
DFF   = the Revenue Management flexfield code, one of the codes Prerequisite 0 lists (VERIFIED with VRM_MEA_THRESHOLD_AMTS and VRM_CARVEOUT_THRESHOLD_AMTS, which had no context). Take one that has no user context yet; another person may have used a flexfield since, so check.
CTX   = new context code = PREFIX + short name (e.g. GAPFILL_XX_CTX1)
SEG   = new segment code = PREFIX + short name, at most 30 characters
COL   = an ATTRIBUTE column (ATTRIBUTE1 is VERIFIED; ATTRIBUTE1 to ATTRIBUTE15 is a GUESS; Step 1 lists the global ones, VERIFIED none on VRM_MEA_THRESHOLD_AMTS), e.g. ATTRIBUTE1
VS    = an existing character value set, e.g. Text 150
DAY   = today's date as the export writes it, yyyy/mm/dd (server date; near midnight use the date the export shows on your row)
```
Git Bash: paths as `E:/...`; `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`.

## Sign-in
`cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600` (a person completes the browser page on port 8765; with a valid cached sign-in it returns at once). About one hour. If a step fails with HTTP 401/403 or hangs, sign in again and repeat the step (an import only after checking with an export that it did not run). Never print tokens, the server address or user names; never copy FSCR's output file names; never print the ZIP's `ASM_SETUP_CSV_METADATA.xml` (it holds the environment name and a user).

## Prerequisites
0. List the Revenue Management flexfields and pick DFF (read only):
   ```bash
   cd "<RUN>"; python -B "<W>" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode LIKE 'VRM%'" --query onlyData=true --query limit=200 --no-open-browser --output vrm_list.json > vrm_list.log 2>&1
   python -I -c "import json; d=json.load(open('vrm_list.json',encoding='utf-8')); print(d['count'], [r['DescriptiveFlexfieldCode'] for r in d['items']])"
   ```
   VERIFIED: 43 flexfields, all starting `VRM_`. Find the ones with no context in ONE call and pick one with `contexts []`, `DeploymentStatus DEPLOYED` and `ProtectedFlag N`:
   ```bash
   cd "<RUN>"; python -B "<W>" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode LIKE 'VRM%'" --query "expand=contexts,globalSegments" --query onlyData=true --query limit=200 --no-open-browser --output vrm_detail.json > vrm_detail.log 2>&1
   python -I -c "import json; d=json.load(open('vrm_detail.json',encoding='utf-8')); print([(r['DescriptiveFlexfieldCode'],r['DeploymentStatus'],r['ProtectedFlag']) for r in d['items'] if not r.get('contexts')])"
   ```
   (VERIFIED: 28 of the 43 had no context; `VRM_PRICE_EFF_PERIODS_VL` has 2 seeded contexts.)
1. Read the flexfield's parent row live (read only, VERIFIED); the builder uses it when the export has none:
   ```bash
   cd "<RUN>"; python -B "<W>" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --no-open-browser --output parent.json > parent.log 2>&1
   python -I -c "import json; print([(r['DescriptiveFlexfieldCode'],r['ApplicationId'],r['ProtectedFlag'],r['DeploymentStatus']) for r in json.load(open('parent.json',encoding='utf-8'))['items']])"
   ```
   One row, `ProtectedFlag N`. Note `DeploymentStatus` (VERIFIED `DEPLOYED`).

## Step 1. Read-only export (VERIFIED, about 1 minute)
```bash
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_VRM_MANAGE_REVENUE_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.log" 2>&1
python -I -c "import sys,glob,zipfile; zipfile.ZipFile(glob.glob(sys.argv[1]+'/*.zip')[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/exp1"
python -I -c "import csv,sys; d,f=sys.argv[1],sys.argv[2]; K='FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode'; rd=lambda n: [r for r in csv.DictReader(open(d+'/'+n,encoding='utf-8-sig')) if r[K]==f]; print('contexts', [r['ContextCode'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv')]); print('global columns', [r['ColumnName'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv')])" "<RUN>/exp1/unz" <DFF>
```
13 CSVs + metadata (`ls "<RUN>/exp1/unz" | wc -l` prints 14). **Case A:** `contexts` is empty: the flexfield has no user context yet (export header only). **Case B:** contexts are listed: once anyone (an earlier test too) has added a context, the export lists the flexfield with ALL its contexts, the seeded ones (if it has any) and earlier test contexts such as the worked example's `GAPFILL_AB_RV1_NCX1`. On the tested environment a flexfield that earlier tests used is Case B (VERIFIED). `<CTX>` must not be among them and `<COL>` must not be in `global columns`. No ZIP: run again into a NEW folder, up to 3 tries, and use that folder in Steps 2 and 4.

## Step 2. Build (offline, VERIFIED)
```bash
cd "<RUN>"; python -I "<H>/dff_context_package.py" --export-dir exp1/unz --dff <DFF> --parent-json parent.json --prefix <PREFIX> --context <CTX> --segment <SEG> --column <COL> --value-set "<VS>" --enabled N --out-dir pay --zip-name dff.zip
```
Success: (Case A only) `parent row of <DFF> taken from parent.json (REST read)`, then `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `..._CONTEXT.csv: 1 rows`, `..._SEGMENT.csv: 1 rows`, `wrote pay\dff.zip`. In Case B the parent comes from the export, so the `taken from parent.json` line does not appear; the other lines are the same. The builder refuses codes without the prefix, an existing context, a segment code over 30 characters and a column used by a global segment.

## Step 3. Import ONCE (VERIFIED)
```bash
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_VRM_MANAGE_REVENUE_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS --task-name "Manage Revenue Management Descriptive Flexfields" --zip-file "<RUN>/pay/dff.zip" --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/imp" > "<RUN>/imp.log" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/imp.log"
grep -h -o -E "A total of [0-9]+ rows were processed\. [0-9]+ rows of them failed|Business object: [^.]+\. Status: [^.\]+|Message Code: [A-Z_0-9]+\. Message Text: [^\]{0,200}" "<RUN>"/imp/*_process_log.txt | sort -u
```
`--zip-file` must be an absolute path. Write down the ProcessId. Success: `A total of 3 rows were processed. 0 rows of them failed` and `Business object: Application Descriptive Flexfield. Status: Completed successfully`. Print only these grep lines. No `*_process_log.txt`: read the last lines of `imp.log` and check with Step 4's export before any new try. Dropped connection after the ProcessId: never import again; wait 2 minutes and go to Step 4.

## Step 4. Read back (VERIFIED)
Export again (Step 1's first two lines with `exp1` replaced by `exp2` everywhere). Then:
- **Case A** (the before-export was empty; now the whole flexfield appears, including Oracle's context segment row): prove that only your two rows were created or updated today:
  ```bash
  cd "<RUN>"; python -I "<H>/check_dff_rows.py" --export-dir exp2/unz --dff <DFF> --date <DAY> --prefix <PREFIX> --expect-context <CTX> --expect-segment <SEG>
  ```
- **Case B** (the flexfield was already in the before-export):
  ```bash
  cd "<RUN>"; python -I "<CMP>" exp1/unz exp2/unz --key "FND_APP_DESCRIPTIVE_FLEXFIELD.csv=DescriptiveFlexfieldCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=SegmentCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv=FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,SegmentCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv=FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,SegmentCode" --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=<CTX>" --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=<SEG>"
  ```
Both print `RESULT: PASS` when only your context and segment were added (Case A: VERIFIED `check_dff_rows.py` PASS; Case B: contexts and segments each go up by exactly 1, VERIFIED on the note flexfield task). `DAY` is needed only in Case A. Check that your context is disabled:
```bash
cd "<RUN>"; python -I -c "import csv,sys; print([(r['ContextCode'],r['EnabledFlag']) for r in csv.DictReader(open('exp2/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv',encoding='utf-8-sig')) if r['ContextCode']==sys.argv[1]])" <CTX>
```
Expect `[('<CTX>', 'N')]` (VERIFIED). Then run prerequisite 1 again into `parent_after.json`: `DeploymentStatus` unchanged (VERIFIED `DEPLOYED`; no deploy step was needed or run).

## Rules and limits
1. A test loads `--enabled N` only; enabling a context shows it to everyone on the flexfield's pages.
2. New contexts only; never send a changed seeded context or segment. There is no delete by CSV.
3. Tested on `VRM_MEA_THRESHOLD_AMTS` and `VRM_CARVEOUT_THRESHOLD_AMTS` (both Case A); the other flexfields are GUESS (same package). A flexfield with contexts is Case B.
4. Tested with one text segment (value set `Text 150`); other display types are GUESS. Tested on one environment (release 11.13.26.10.0).

## Worked example (2026-12-03, codes and ProcessIds only)
| Step | Result |
|---|---|
| Before | task export empty (Case A: header only in all 13 files); parent of `VRM_MEA_THRESHOLD_AMTS` read by REST: no contexts, no global segments, `ProtectedFlag N`, `DEPLOYED` |
| Import | context `GAPFILL_AB_RV1_VCX1` (disabled) + segment `GAPFILL_AB_RV1_VSG1` on `ATTRIBUTE1`, value set `Text 150`: ProcessId 100004744530049; 3 processed, 0 failed |
| Read back | the export now lists the flexfield (parent 1, context 1, segment 1, Oracle's context segment 1); `check_dff_rows.py` PASS: only the context and the segment were created today; REST: context `EnabledFlag N`, `DEPLOYED` before and after |
