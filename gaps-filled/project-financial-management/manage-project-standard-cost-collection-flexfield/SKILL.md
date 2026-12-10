---
skill_id: "gosaas.gap-fills.project-financial-management.manage-project-standard-cost-collection-flexfield"
name: "Manage Project Standard Cost Collection Flexfield (GoSaaS gap fill)"
description: "Add ONE new, disabled context with ONE context-sensitive segment to the seeded descriptive flexfield PROJECTS_STD_COST_COLLECTION (Project Costing Details) through FSCR's setup-task CSV export and import, then prove it by REST and a second export. New contexts only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 13 (batch 25), 2026-12-10. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD"
task_name: "Manage Project Standard Cost Collection Flexfield"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports and REST GETs; one CSV import that adds one new disabled context (with one segment) to PROJECTS_STD_COST_COLLECTION. The flexfield's own row is sent unchanged; no seeded context or segment is sent. Plan as if the context stays (this skill never deletes)."
---

# Manage Project Standard Cost Collection Flexfield (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-10) · **GUESS** = judgment, not tested.

## What it is and when to use
The project standard cost collection flexfield is the seeded descriptive flexfield `PROJECTS_STD_COST_COLLECTION` (application 10036, name "Project Costing Details"; VERIFIED by REST). It holds the project fields (project, task, expenditure type, organization, billable and capitalizable flags and others) on cost documents. Each product page has a seeded context, for example `AP_Invoice_Distribution`, `EXM_Expense_Report_Line`, `INV_Misc_Transactions`, `PO_Purchase_Order_Line` and `PJC_All` (VERIFIED: 14 seeded contexts, all enabled). The six "Manage Project Standard Cost Collection Flexfield" tasks (main, Expenses, Grants Management, Inventory, Payables, Purchasing) all export and import this same flexfield (VERIFIED).
Use this skill to add a **new context** with one **new** segment. Never send a seeded context or segment: a row with an existing code would update it and change every cost document page.
The new context is loaded **disabled** (`EnabledFlag=N`), so no page shows it and nothing changes for other people (VERIFIED by REST: the 14 seeded contexts were unchanged after the import).

## Placeholders
```text
FSCR    = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS    = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PY      = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX  = your test prefix, e.g. FSCRT_<INITIALS>_GF_
CONTEXT = the new context code: PREFIX + short name, upper case letters, digits, _ (e.g. PREFIX + DSC9). Must not exist yet.
SEGMENT = the new segment code: PREFIX + short name (e.g. PREFIX + SSC9). Max 30 characters (the builder refuses longer).
COLUMN  = BILLABLE_FLAG (a registered column of this flexfield; see Rules)
VSET    = PJC_YES_NO_LOOKUP (the value set the seeded segments on BILLABLE_FLAG use)
```
Pick CONTEXT and SEGMENT codes that do not exist yet (Step 2 lists the existing ones). Do not reuse the names of the worked example.
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables such as `CONTEXT=...` at the top of the same block and use `"$CONTEXT"`).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. On Windows Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls: set them again in each call.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export and import file names start with the environment name; never copy them into reports. Never open the metadata XML in a report: it holds a user name. The export CSVs hold user names in `CreatedBy` / `LastUpdatedBy`: never print whole rows.
- If an export makes no ZIP (`NO ZIP`), run it again into a NEW folder (read-only; up to 3 times) and use that folder from then on. VERIFIED: once the flexfield holds its seeded contexts, this task's export sometimes ran 10 to 15 minutes and ended with `Error: Remote end closed connection without response` and no ZIP; the next try worked in about 30 seconds. Run long exports in the background or with a tool timeout of at least 20 minutes.
- **Network drop during the import:** if `import.out` shows an error and **no** ProcessId line, do **not** import again at once. Wait 2 minutes, then read the contexts by REST (Step 2 command, into a new file): if CONTEXT is not there, nothing was created; try once more. If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. GUESS (no drop happened in this task's test).
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts and `rest_call.py` with `<PY> -B` (never `-I` for `rest_call.py`: it imports FSCR's REST client). The GoSaaS helpers run with `<PY> -I`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
1. The flexfield's own row. A context row is processed only when its flexfield row is in the same ZIP, so the builder copies that row **unchanged**: from this task's export when it holds it, otherwise from a REST read (Step 2 writes `parent.json`). VERIFIED: before anyone had imported into this flexfield, every one of the six tasks exported 13 header-only files (0 rows); after the first import, the export holds the flexfield row, its 15+ contexts and all their segments.
2. The value set `PJC_YES_NO_LOOKUP` (seeded; VERIFIED: the seeded segments on `BILLABLE_FLAG` use it).
No other record is needed.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv; [print(f.replace(chr(92),'/').split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 13 CSV files plus `ASM_SETUP_CSV_METADATA.xml` (not counted). VERIFIED. `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` holds 0 rows (nobody imported into the flexfield yet) or 1 row (`PROJECTS_STD_COST_COLLECTION`); both are normal.

## Step 2. Read the flexfield and its contexts by REST (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
<PY> -B "$H" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='PROJECTS_STD_COST_COLLECTION'" --no-open-browser --output "<RUN>/parent.json" > "<RUN>/rest1.out" 2>&1; echo "rc=$?"
E=$(<PY> -I -c "import json,re,sys; i=json.load(open(sys.argv[1]))['items'][0]; print(re.sub(r'^https?://[^/]+','',[l['href'] for l in i['links'] if l.get('name')=='contexts'][0]))" "<RUN>/parent.json")
<PY> -B "$H" "<FSCR>" "$E" --query limit=100 --no-open-browser --output "<RUN>/contexts_before.json" > "<RUN>/rest2.out" 2>&1; echo "rc=$?"
<PY> -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('contexts', d['count'], [(i['ContextCode'], i['EnabledFlag']) for i in d['items']])" "<RUN>/contexts_before.json"
```
- Both `rc=0` = the reads worked. The child resources must be read through the `contexts` link of the flexfield row (as above): a path built by hand returned HTTP 404 (VERIFIED). The REST client hides the server address in its output.
- CONTEXT must not be in the list. Seeded contexts end in names such as `AP_Invoice_Distribution`; earlier test contexts start with a PREFIX and are disabled (`N`).

## Step 3. Build the package and import
Approval: the person must approve the environment, the task and CONTEXT before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/dff_context_package.py" \
  --export-dir "<RUN>/export_before/unz" --dff PROJECTS_STD_COST_COLLECTION --prefix <PREFIX> \
  --context <CONTEXT> --segment <SEGMENT> --column BILLABLE_FLAG --value-set PJC_YES_NO_LOOKUP --enabled N \
  --parent-json "<RUN>/parent.json" --out-dir "<RUN>/payload" --zip-name dff.zip
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD --task-name "Manage Project Standard Cost Collection Flexfield" \
  --zip-file "<RUN>/payload/dff.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- The builder uses the flexfield row of the export when the export has it, and the REST row (`--parent-json`) only when the export has none (it then prints `parent row ... taken from parent.json (REST read)`). It must print `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `..._CONTEXT.csv: 1 rows`, `..._SEGMENT.csv: 1 rows` and `wrote <RUN>/payload/dff.zip`. VERIFIED (both ways). If it prints `refused:`, do NOT import; fix the value it names.
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- `Completed with errors` and `A total of 0 rows were processed` means Oracle refused the whole package and created nothing. VERIFIED with a segment on `RESERVED_ATTRIBUTE2` (message FND-2637, "The column ... is not a registered column"; the after-export was still empty).

## Step 4. Read back (REST before vs after, then a second export)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
E=$(<PY> -I -c "import json,re,sys; i=json.load(open(sys.argv[1]))['items'][0]; print(re.sub(r'^https?://[^/]+','',[l['href'] for l in i['links'] if l.get('name')=='contexts'][0]))" "<RUN>/parent.json")
<PY> -B "$H" "<FSCR>" "$E" --query limit=100 --no-open-browser --output "<RUN>/contexts_after.json" > "<RUN>/rest3.out" 2>&1; echo "rc=$?"
<PY> -I -c "
import json,sys
S={'links','LastUpdateDate','LastUpdatedBy','CreationDate','CreatedBy'}
rd=lambda p: {i['ContextCode']:{k:v for k,v in i.items() if k not in S} for i in json.load(open(p))['items']}
b,a=rd(sys.argv[1]),rd(sys.argv[2]); c=sys.argv[3]
add=sorted(set(a)-set(b)); rem=sorted(set(b)-set(a)); chg=[k for k in b if k in a and a[k]!=b[k]]
print('contexts', len(b), '->', len(a), 'added', add, 'removed', rem, 'changed', chg)
ok = c in add and not rem and not chg and a[c]['EnabledFlag']=='N'
print(c, 'enabled', a.get(c,{}).get('EnabledFlag')); print('READBACK:', 'PASS' if ok else 'FAIL')
" "<RUN>/contexts_before.json" "<RUN>/contexts_after.json" <CONTEXT>
```
`READBACK: PASS` = only CONTEXT was added (disabled), no context was removed or changed. VERIFIED. This is the main proof.

Then make a second export and compare it with the first:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode \
  --expect ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=<CONTEXT>
<PY> -I -c "import csv,sys; r=[x for x in csv.DictReader(open(sys.argv[1]+'/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv',encoding='utf-8-sig')) if x['ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.ContextCode']==sys.argv[2]]; print(sys.argv[2], 'segments', [(x['SegmentCode'], x['ColumnName'], x['ValueSetCode']) for x in r])" "<RUN>/export_after/unz" <CONTEXT>
```
- `RESULT: PASS` = nothing removed or changed and CONTEXT among the added rows. VERIFIED. Segment codes repeat across contexts (every seeded context has its own `PROJECT_ID`, `TASK_ID`... segments), so only the context file is keyed; the segment file is compared row by row.
- If the before-export was empty (first import ever into this flexfield), the flexfield row, all seeded contexts and all their segments show as "added": the export lists them once the flexfield has a user context. That is not a change; the REST read-back above proves no seeded context changed. VERIFIED
- The last command must print SEGMENT on `BILLABLE_FLAG` with `PJC_YES_NO_LOOKUP`. VERIFIED

## Rules and limits
1. New contexts only; never import a full export and never send a seeded context or segment.
2. Use only a **registered** column of this flexfield. VERIFIED registered (used by the seeded `PJC_All` segments): `PROJECT_ID`, `TASK_ID`, `EXPENDITURE_ITEM_DATE`, `EXPENDITURE_TYPE_ID`, `ORGANIZATION_ID`, `CONTRACT_ID`, `RESERVED_ATTRIBUTE1`, `BILLABLE_FLAG`, `CAPITALIZABLE_FLAG`, `WORK_TYPE_ID`. VERIFIED not registered: `RESERVED_ATTRIBUTE2` (FND-2637). This skill uses `BILLABLE_FLAG` with `PJC_YES_NO_LOOKUP`; another column needs its own matching value set (GUESS).
3. Keep all files of the export in the package (the builder does); the flexfield row and the metadata XML unchanged.
4. Load the context disabled. Never deploy the flexfield from this skill.
5. Test contexts stay (no delete).
6. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-10). Do not reuse these names.
| Step | Result |
|---|---|
| Try 1 | context `FSCRT_AA_GF_DSC1`, segment on `RESERVED_ATTRIBUTE2` with Text 150: ProcessId 100004744596869, Completed with errors, 0 rows processed (FND-2637 not a registered column); after-export still empty: nothing created |
| Export before (try 2) | 13 files, 0 rows (nobody had imported into the flexfield); parent row read by REST |
| New records | context `FSCRT_AA_GF_DSC2` (disabled) with segment `FSCRT_AA_GF_SSC2` on BILLABLE_FLAG, value set PJC_YES_NO_LOOKUP |
| Import | ProcessId 100004744596886: 3 rows processed, 0 failed; IMPORT: PASS |
| Export after + compare | contexts 0 -> 15; RESULT PASS (seeded rows show as added after the first import; REST: contexts 14 -> 15, added only the new context, removed 0, changed 0) |
