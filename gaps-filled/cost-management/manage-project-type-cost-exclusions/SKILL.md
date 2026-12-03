---
task_code: ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS
---
# Manage Project Type Cost Exclusions (ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.2. v1.0.1: Prerequisite 1 gives the exact commands and rows for your own project type. v1.0.2: broken line breaks in Prerequisite 1c fixed, ProcessId line added. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
Project type cost exclusions list the project types whose project-tracked supply chain transactions are NOT sent to Project Costing. The list is one row per excluded project type. This skill adds one row for a project type of your own, so no real project is affected.

Use this skill to create a NEW project type cost exclusion row through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your own test project type (Prerequisite 1): `<PREFIX>` plus a short upper-case suffix, at most 20 characters (GUESS limit; 18 VERIFIED) |
| `<TODAY>` | today's date as `YYYY/MM/DD` (only where a row asks for it) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The FSCR export and import commands below already carry `--token-cache auto --no-open-browser`; `rest_read.py` adds them itself, and the other helpers work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. A project type of your own, `<NAME>` (it is also the exclusion row). Check first whether it exists:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" projectTypesLOV "q=ProjectType='<NAME>'" --fields ProjectType,StartDateActive
```
`count 1` = it exists: go to Step 1. `count 0` = make it by the FSM CSV of task `PJF_MANAGE_PROJECT_TYPES` (VERIFIED three times):
a. Export (same command as Step 1 below, with `--task-code PJF_MANAGE_PROJECT_TYPES` and output folder `<RUN>/export_pt`).
b. Write `<RUN>/pt_rows.json` (these values copy a plain test type: no billing, burdening or capitalization; no class categories):
```json
{
  "PJF_PROJECT_TYPE.csv": [
    {"ProjectType": "<NAME>", "StartDateActive": "<TODAY>", "Description": "<NAME> test project type", "SetCode": "COMMON",
     "EnableBillingFlag": "N", "EnableCapitalizationFlag": "N", "BurdenCostFlag": "N", "CostSchOverrideFlag": "N",
     "BurdenAccountFlag": "N", "BurdenAmtDisplayMethod": "S", "InterfaceCompleteAssetFlag": "N", "CapitalEventProcessing": "N",
     "AssetAllocationMethod": "N", "VendorInvoiceGroupingCode": "G", "BurdenCostJournalFlag": "N", "TotalBurdenedJournalFlag": "N",
     "CintSchOverrideFlag": "N", "SponsoredFlag": "N", "AutoAssetCreateFlag": "N", "AutoAssetLineAllocateMode": "ALL_COSTS"}
  ],
  "PJF_PROJECT_TYPE_TRANSLATION.csv": [
    {"PJF_PROJECT_TYPE.ProjectType": "<NAME>", "ProjectType": "<NAME>", "Description": "<NAME> test project type",
     "SourceLang": "US", "Language": "US"}
  ]
}
```
c. Build and import (keep the ProcessId):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_pt/"*.zip --rows "<RUN>/pt_rows.json" \
  --prefix <PREFIX> --out "<RUN>/pt.zip" --max-len ProjectType=20
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJF_MANAGE_PROJECT_TYPES --zip-file "<RUN>/pt.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import_pt" --token-cache auto --no-open-browser > "<RUN>/import_pt.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import_pt.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import_pt/"*process_log.txt
```
Want `IMPORT RESULT: OK (0 failed objects)` (2 objects; the log names "Project Type Class Category" and marks "Project Type" as "already processed": normal, VERIFIED), then the `projectTypesLOV` check above gives `count 1`.
Never exclude a project type that real projects use: it stops their supply chain costs from reaching Project Costing.

Windows, Git Bash: give `<RUN>` as `E:/...`, never `/e/...` (with `MSYS_NO_PATHCONV=1` a `/e/...` path becomes a folder `E:\e\...`).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_RCS_PROJECT_TYPE_COST_EXCLUSIONS.csv` (one column `ProjectType`; 0 rows when this skill was written; other testers' rows may be there now, a non-zero count before is normal).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "ORA_RCS_PROJECT_TYPE_COST_EXCLUSIONS.csv": [
    {"ProjectType": "<NAME>"}
  ]
}
```
The row is only the project type name as `projectTypesLOV` shows it (VERIFIED).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len ProjectType=20
```
It must print `wrote ... load.zip` with 1 row in `ORA_RCS_PROJECT_TYPE_COST_EXCLUSIONS.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep prints nothing, the ProcessId is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`. `StatusCode: (unknown)` in FSCR's own output is normal. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4 (the record may already exist).

## Step 4: Read back
1. Export again (same command as Step 1, output folder `<RUN>/export_after`; again exactly one `*.zip`), then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `ORA_RCS_PROJECT_TYPE_COST_EXCLUSIONS.csv` (ONE new row). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. No REST read-back is used for the exclusion row (no resource name was tried). The export compare in point 1 is the proof (VERIFIED).

## Rules and limits
- Add only your own test project type; never a type that real projects use.
- New rows only; the CSV route has no delete, so the test row stays (harmless for a type no project uses).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own project type `GAPFILL_AB_CM4_PT1` (ProcessId 100004743560358, project types 9 -> 10); exclusion row ProcessId 100004744527009: rows 0 -> 1, existing changed 0. Fresh F: project type `GAPFILL_AB_CM4_PT2F` (100004743560430), row 100004744526571. R v1.0.1: `GAPFILL_AB_CM4_PT3R` (100004743560489), row 100004744525600.
