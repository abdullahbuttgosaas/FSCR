"""Added by GoSaaS. Offline. Writes SKILL.md for the 7 PFM attachment-category tasks from one template."""
import sys
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
TASKS = [
 # folder, code, name, product, like, own name, pid, area
 ("manage-grants-attachment-categories","ORA_GMS_MANAGE_ATTACHMENT_CATEGORIES","Manage Grants Management Attachment Categories","GMS","ORA_GMS_%","FSCRT_AA_GF_GMA1","100004743530461","Grants Management"),
 ("manage-project-billing-attachment-categories","ORA_PJB_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Billing Attachment Categories","PJB","PJB_%","FSCRT_AA_GF_PBA1","100004744488253","Project Billing"),
 ("manage-project-control-attachment-categories","ORA_PJO_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Control Attachment Categories","PJO","PJO_%","FSCRT_AA_GF_POA1","100004744490113","Project Control"),
 ("manage-project-costing-attachment-categories","ORA_PJC_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Costing Attachment Categories","PJC","PJC_%","FSCRT_AA_GF_PCA1","100004744489092","Project Costing"),
 ("manage-project-foundation-attachment-categories","ORA_PJF_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Foundation Attachment Categories","PJF","PJF_%","FSCRT_AA_GF_PFA2","100004744489075","Project Foundation"),
 ("manage-project-management-attachment-categories","ORA_PJT_MANAGE_APPLICATIONS_CORE_ATTACHMENT_CATEGORIES","Manage Project Management Attachment Categories","PJT","PJT_%","FSCRT_AA_GF_PTA1","100004743531347","Project Management"),
 ("manage-project-resource-management-attachment-categories","ORA_PJR_MANAGE_APPLICATIONS_CORE_ATTACHMENT_CATEGORIES","Manage Project Resource Management Attachment Categories","PJR","PJR_%","FSCRT_AA_GF_PRA1","100004744488238","Project Resource Management"),
]
T = r'''---
skill_id: "gosaas.gap-fills.project-financial-management.{folder}"
name: "{name} (GoSaaS gap fill)"
description: "Add ONE new attachment category to the {area} module ({prod}) through FSCR's setup-task CSV export and import, with the module's ModuleId read live by REST, then prove it with a second export. New categories only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 4 (batches 07-08), 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "{code}"
task_name: "{name}"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "core.fusion-api.apps-common (attachments reference: attachment-categories.md)"
side_effects:
  - "Read-only CSV exports and REST GETs; one CSV import that adds one new attachment category to the {prod} module. Plan as if it stays (this skill never deletes)."
---

# {name} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task (see `core/fusion-api/apps-common/attachments/references/attachment-categories.md`) but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
Attachment categories group the files users attach to records. This task keeps the categories that belong to the **{area}** Applications Core module (module key `{prod}`). The task export is scoped to that module (VERIFIED: scope `moduleType=APPLICATION`, `moduleKey={prod}`), so it lists only categories whose `ModuleId` is the {prod} module.
Use this skill to add a **new** category. Do not use it to change or delete an existing category: a row with an existing `CategoryName` would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new category name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS from the longest name seen in an export: 30)
DESC     = a short description. Default: "GoSaaS gap fill test attachment category"
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls.
- **Never read the import log or the export metadata XML with cat, sed or grep**: they hold the environment name and the submitting user name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `read_import_log.py` prints `IMPORT: FAIL` for this task even when it worked, because the log ends with a second line `A total of 0 rows were processed` (VERIFIED). Trust `Total Objects Failed: 0` plus the Step 5 read-back; never import again because of that FAIL line.
- FSCR's export and import file names start with the environment name; never copy them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code {code} --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts with their full path and `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`).
- On HTTP 401/403, or a call that hangs with no output, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **The {prod} module's ModuleId** (read live in Step 2; never copy it from this file or an export). Without it the import says `1 rows were processed. 0 rows of them failed` but **creates nothing** (VERIFIED: our first try with an empty ModuleId was absent from both this task's export and the global Manage Attachment Categories export).
Nothing else: the category is a stand-alone record. Mapping it to an entity (`ORA_FND_APP_ATTACHMENT_CATEGORY.csv`) is optional and not covered here (GUESS: needs the module's entity names).

## Step 1. Read-only export (shows the scope and the current categories)
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code {code} --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 3 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `FND_APP_ATTACHMENT_CATEGORY.csv` (columns CategoryName, ApplicationId, CreatedBy, CreationDate, Description, LastUpdateDate, LastUpdateLogin, LastUpdatedBy, ModuleId, UserName) and `ORA_FND_APP_ATTACHMENT_CATEGORY.csv` (CategoryName, EntityName, audit columns, ModuleId). The row-count command lists the 2 CSV files only. On a clean environment both hold 0 rows (VERIFIED). After earlier runs of this skill, `FND_APP_ATTACHMENT_CATEGORY.csv` lists those categories (for example the worked example's category) while `ORA_FND_APP_ATTACHMENT_CATEGORY.csv` stays at 0, because this skill adds no entity rows (VERIFIED). Both are normal; check that your NAME is not among the listed categories.

## Step 2. Read the module's ModuleId by REST (read only)
Every standard lookup type of the product carries the module's ModuleId (VERIFIED: all {prod} lookup types had one and the same ModuleId, and a category sent with it appeared in this task's export).
```bash
export PYTHONUTF8=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups \
  --query onlyData=true --query "q=LookupType LIKE '{like}'" --query fields=LookupType,ModuleId --query limit=500 \
  --no-open-browser --output "<RUN>/module_lookups.json"; echo "rc=$?"
MID=$(<PY> -I "<GAPS>/project-financial-management/scripts/module_id_from_lookups.py" "<RUN>/module_lookups.json"); echo "ModuleId read: ${{#MID}} characters"
```
Expect `REST GET OK http=200 count=<n>` and `ModuleId read: 32 characters`. The helper STOPs if the lookup types disagree on the ModuleId; then STOP and report (do not guess).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
MID=$(<PY> -I "<GAPS>/project-financial-management/scripts/module_id_from_lookups.py" "<RUN>/module_lookups.json")
<PY> -I "<GAPS>/project-financial-management/scripts/attachment_category_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --name <NAME> --description "<DESC>" --module-id "$MID" --max-len 30
```
Expect `FND_APP_ATTACHMENT_CATEGORY.csv: 1 row(s)`, `ORA_FND_APP_ATTACHMENT_CATEGORY.csv: 0 row(s)` and the ZIP path (VERIFIED). The builder keeps the metadata XML unchanged, uses the export's headers, sets `UserName` (the category's display name) to NAME, leaves `ApplicationId` and the audit columns empty (VERIFIED: Oracle accepts them empty), and refuses a NAME without PREFIX, longer than 30, or already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code {code} --task-name "{name}" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED), in this order: `Business object: Application Attachment Category. Status: In progress`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Application Attachment Category. Status: Completed successfully`, `A total of 0 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, and then a false `IMPORT: FAIL` (see the rule above). Because of that false FAIL, `read_import_log.py` exits with code 1, so a tool may show this block as failed: judge by `Total Objects Failed: 0` and Step 5, never by the exit code.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code {code} --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
MID=$(<PY> -I "<GAPS>/project-financial-management/scripts/module_id_from_lookups.py" "<RUN>/module_lookups.json")
<PY> -I "<GAPS>/project-financial-management/scripts/attachment_category_readback.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" <NAME> "$MID"
```
`READBACK: PASS` = no category or entity row removed or changed, and NAME was added with the module's ModuleId (VERIFIED). This is the proof: there is no REST resource for attachment categories in this route (FSCR's attachments reference says not to use one).

## Rules and limits
1. New categories only; never send an existing CategoryName and never import a full export.
2. Keep all 3 files in the package; the metadata XML unchanged.
3. Always send the module's ModuleId (Step 2). An empty ModuleId creates nothing although the log says 0 failed (VERIFIED).
4. Test categories stay (no delete).
5. Tested on one environment, release 11.13.26.10.0. The same pattern worked for all 7 Project Financial Management attachment-category tasks (GMS, PJB, PJC, PJF, PJO, PJR, PJT) on 2026-12-01 (VERIFIED).

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 0 category rows, 0 entity rows |
| ModuleId | read from {prod} standard lookup types: one value, 32 characters |
| New category | `{own}`, description "GoSaaS gap fill test attachment category", ApplicationId empty |
| Import | ProcessId {pid}: 1 row processed, 0 failed; Total Objects Failed 0 |
| Export after + read-back | category added 1, removed 0, changed 0; ModuleId matches: READBACK PASS |
{extra}'''
PJF_EXTRA = "| Earlier try (same day) | `FSCRT_AA_GF_PFA1` sent with ModuleId empty: ProcessId 100004744490045, log 1 row processed 0 failed, but absent from this task's export and from the global Manage Attachment Categories export: nothing was created |\n"
for folder, code, name, prod, like, own, pid, area in TASKS:
    d = MOD / folder
    d.mkdir(exist_ok=True)
    (d / "SKILL.md").write_text(T.format(folder=folder, code=code, name=name, prod=prod, like=like, own=own, pid=pid, area=area,
                                          extra=PJF_EXTRA if prod == "PJF" else ""), encoding="utf-8")
    print("wrote", folder)
