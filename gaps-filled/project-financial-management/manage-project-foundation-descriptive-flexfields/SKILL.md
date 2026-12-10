---
skill_id: "gosaas.gap-fills.project-financial-management.manage-project-foundation-descriptive-flexfields"
name: "Manage Project Foundation Descriptive Flexfields (GoSaaS gap fill)"
description: "Add ONE new, disabled context with ONE context-sensitive text segment to a descriptive flexfield of this task through FSCR's setup-task CSV export and import, then prove it with a second export. New contexts only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 12 (batch 24), 2026-12-10. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS"
task_name: "Manage Project Foundation Descriptive Flexfields"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports; one CSV import that adds one new disabled context (with one segment) to the flexfield you choose. The flexfield's own row is sent unchanged. Plan as if the context stays (this skill never deletes)."
---

# Manage Project Foundation Descriptive Flexfields (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-10) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains the project foundation flexfields: the project header flexfield and the project task flexfield. Its export scope holds two flexfields: `PJF_PROJECTS_DESC_FLEX` and `PJF_TASK_STRUCTURE_DFF` (VERIFIED). A descriptive flexfield (DFF) adds extra fields to a page: global segments show always, context-sensitive segments show only for their context.
Use this skill to add a **new context** with one **new** text segment. Do not use it to change, enable or delete an existing context or segment, or to add a global segment: those change what every user of the page sees.
The new context is loaded **disabled** (`EnabledFlag=N`), so no page shows it and nothing changes for other people. Making it visible needs an enabled context and a flexfield deployment: GUESS, not part of this skill.

## Placeholders
```text
FSCR    = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS    = the gaps-filled folder that holds project-financial-management/scripts/ (in this pack: <FSCR>/gaps-filled)
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PY      = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX  = your test prefix, e.g. FSCRT_<INITIALS>_GF_
DFF     = the flexfield code: one of `PJF_PROJECTS_DESC_FLEX`, `PJF_TASK_STRUCTURE_DFF` (pick the one the new fields belong to; our test used `PJF_PROJECTS_DESC_FLEX`)
CONTEXT = the new context code: PREFIX + short name, upper case letters, digits, _ (e.g. PREFIX + DPF9). Must not exist yet.
SEGMENT = the new segment code: PREFIX + short name (e.g. PREFIX + SPF9). Max 30 characters (the builder refuses longer).
COLUMN  = the table column the segment uses: a character column that NO global segment of DFF uses (Step 2 lists them). Our test used ATTRIBUTE19.
```
Pick CONTEXT and SEGMENT codes that do not exist yet (Step 2 lists the existing ones). Do not reuse the names of the worked example.
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables such as `CONTEXT=...` at the top of the same block and use `"$CONTEXT"`).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. On Windows Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls: set them again in each call.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export and import file names start with the environment name; never copy them into reports. Never open the metadata XML in a report: it holds a user name. The export CSVs hold user names in `CreatedBy` / `LastUpdatedBy`: never print whole rows.
- If an export makes no ZIP (`NO ZIP`), run it again into a NEW folder (read-only; up to 3 times) and use that folder from then on.
- **Network drop during the import:** if `import.out` shows an error and **no** ProcessId line, do **not** import again at once. Wait 2 minutes, then run a new export (Step 4): if CONTEXT is not there, nothing was created; try once more. If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. GUESS (no drop happened in this task's test).
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts with `<PY> -B`. The GoSaaS helpers run with `<PY> -I`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
1. The flexfield DFF must already have its own row in this task's export (`FND_APP_DESCRIPTIVE_FLEXFIELD.csv`). The export lists only flexfields that already have at least one user context or segment (VERIFIED: in our environment `PJF_PROJECTS_DESC_FLEX` and `PJF_TASK_STRUCTURE_DFF` had one). A context row is processed only when its flexfield row is in the same ZIP, so the builder copies that row **unchanged** from the export. If DFF has no row there, STOP: this skill does not cover it (the builder's `--parent-json` option needs the row from a REST read, GUESS, not tested for this task).
2. The value set `Text 150` (a seeded character value set) is used for the segment. VERIFIED (existing test segments of this flexfield use it too).
No other record is needed.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv; [print(f.replace(chr(92),'/').split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 13 CSV files plus `ASM_SETUP_CSV_METADATA.xml` (not counted). VERIFIED. The ones that matter: `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` (flexfield rows), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv` (contexts), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv` (context-sensitive segments), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv` (global segments). Row counts grow with every earlier test; any count is normal.

## Step 2. List the flexfields, contexts, segments and used columns (codes only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I -c "
import csv,sys
d=sys.argv[1]+'/'; P='FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode'
rd=lambda n: list(csv.DictReader(open(d+n,encoding='utf-8-sig')))
print('flexfields:', [r['DescriptiveFlexfieldCode'] for r in rd('FND_APP_DESCRIPTIVE_FLEXFIELD.csv')])
for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv'): print('context', r[P], r['ContextCode'], 'enabled', r['EnabledFlag'])
for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv'): print('segment', r[P], r['SegmentCode'], r['ColumnName'])
print('global segment columns:', sorted((r[P], r['ColumnName']) for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv')))
" "<RUN>/export_before/unz"
```
- DFF must be in the `flexfields:` list (else STOP, see Prerequisite 1). This task's export holds two flexfields; the builder copies only the row of the DFF you name. The same flexfields are also in the scope of the tasks Manage Project Descriptive Flexfields and Manage Project Task Descriptive Flexfields: a context made here shows in their exports too (VERIFIED).
- CONTEXT and SEGMENT must not be in the lists. COLUMN must not be a global segment column of DFF. A context-sensitive column already used by **another** context is fine: each context has its own segments (VERIFIED: our test context reused the column of an earlier test context). Use the same kind of column the existing segments of DFF use (for example `ATTRIBUTE1`..`ATTRIBUTE30`, or `ATTRIBUTE_CHAR1`.. when the flexfield's segments use those).

## Step 3. Build the package and import
Approval: the person must approve the environment, the task and CONTEXT before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/dff_context_package.py" \
  --export-dir "<RUN>/export_before/unz" --dff <DFF> --prefix <PREFIX> \
  --context <CONTEXT> --segment <SEGMENT> --column <COLUMN> --value-set "Text 150" --enabled N \
  --out-dir "<RUN>/payload" --zip-name dff.zip
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS --task-name "Manage Project Foundation Descriptive Flexfields" \
  --zip-file "<RUN>/payload/dff.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- The builder must print `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `..._CONTEXT.csv: 1 rows`, `..._SEGMENT.csv: 1 rows` and `wrote <RUN>/payload/dff.zip`. VERIFIED. It writes every other file of the export header only, copies the metadata XML unchanged, and refuses a code without PREFIX, an existing context, a segment code over 30 characters and a column used by a global segment.
- If the builder prints `refused:`, do NOT import; fix the value it names.
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed` (flexfield row + context + segment), `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=SegmentCode \
  --expect ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=<CONTEXT> --expect ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=<SEGMENT>
```
`RESULT: PASS` = nothing removed or changed in any file (the flexfield row shows `changed 0`) and CONTEXT and SEGMENT are among the added rows. VERIFIED. On the `added:` lines the two keyed files show only the codes. If another person loads into the same flexfield at the same time, their codes also show as added: that is not a change.
Then check that the new context is disabled:
```bash
<PY> -I -c "import csv,sys; r=[x for x in csv.DictReader(open(sys.argv[1]+'/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv',encoding='utf-8-sig')) if x['ContextCode']==sys.argv[2]]; print(sys.argv[2], 'found' if r else 'NOT FOUND', 'enabled', r[0]['EnabledFlag'] if r else '-')" "<RUN>/export_after/unz" <CONTEXT>
```
Expect `found enabled N`. VERIFIED

## Rules and limits
1. New contexts only; never import a full export and never send an existing context or segment.
2. Keep all files of the export in the package (the builder does); the flexfield row and the metadata XML unchanged.
3. Load the context disabled. Never add global segments and never deploy the flexfield from this skill.
4. Test contexts stay (no delete).
5. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-10). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | flexfield PJF_PROJECTS_DESC_FLEX: 11 context rows and 10 segment rows in the task export (earlier test contexts, all disabled) |
| New records | context `FSCRT_AA_GF_DPF1` (disabled) with segment `FSCRT_AA_GF_SPF1` on column ATTRIBUTE19, value set Text 150 |
| Import | ProcessId 100004744594628: 3 rows processed, 0 failed; IMPORT: PASS |
| Export after + compare | contexts 11 -> 12, segments 10 -> 11; added only the two new codes, removed 0, changed 0: RESULT PASS; context enabled N |
