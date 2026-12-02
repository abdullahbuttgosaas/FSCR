---
task_code: CST_MANAGE_COST_PROFILES
---
# Manage Cost Profiles (CST_MANAGE_COST_PROFILES): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A cost profile says how items are costed (cost method such as standard or perpetual average, valuation structure, cost component mapping, and rules for negative quantities, returns and so on). It belongs to a reference data set and is assigned to items or cost organizations in other tasks. This skill creates one new cost profile that nothing uses.

Use this skill to create a NEW cost profile through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new record's code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters |
| `<SET>` | the reference data set of the profile (`COMMON` in our test) |
| `<VS>`, `<VS_SET>` | a valuation structure code and its set (Prerequisite 1) |
| `<MAPPING>` | a cost component mapping group code read from the export (`ComponentGroupCode` of an existing profile) |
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
1. A valuation structure. Use your own, made with the skill `manage-valuation-structures` (same `gaps-filled/cost-management` folder); if it already exists, do not create it again. Check it in the export of task `CST_MANAGE_VALUATION_STRUCTURES` (`inspect_export.py <zip> --grep <VS>`). `<VS>` is its `ValStructureCode`, `<VS_SET>` its `SetCode` (VERIFIED with an own EXPENSE structure in `COMMON`).
2. `<MAPPING>`: read a `ComponentGroupCode` from an existing profile in Step 1's export (it is only referenced; nothing changes on it).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_COST_PROFILES --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `CST_COST_PROFILE.csv` (every cost profile: 16 rows in our test, 26 columns). Use `--rows 3` to see full sample rows.
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "CST_COST_PROFILE.csv": [
    {"SetCode": "<SET>", "CostProfileCode": "<NAME>", "CostProfileDesc": "<NAME> test cost profile",
     "ValStructureCode": "<VS>", "ValuationStrpSetCode": "<VS_SET>", "CostByUomType": "PRIMARY",
     "ComponentGroupCode": "<MAPPING>", "CostMethodCode": "STANDARD", "NegativeQtyCode": "ALWAYS",
     "QuantityFlowCode": "FIFO", "PropagateCostAdjFlag": "N", "ReceiptWithoutCostCode": "CURRENT",
     "ReferencedRmaCostCode": "SO_COST", "UnreferencedRmaCostCode": "ITEM_COST",
     "OperationScrapCostType": "EXPENSE", "ProvisionalCompletionType": "VALUE_AT_STANDARD",
     "ProcessProvCompletionType": "VALUE_AT_STANDARD", "OperationScrapValuationType": "VALUE_IMMEDIATE_WOCLOSE",
     "IgnoreIntraVuXferFlag": "N", "EnforceTxnDateOrderFlag": "N", "SummarizeLotsFlag": "Y",
     "SummarizeSerialsFlag": "Y", "AcctIntraVuPickTxnFlag": "N", "CostAdjustmentLevelCode": "VALUATION_UNIT"}
  ]
}
```
These values copy an existing STANDARD-cost profile of the export, with your own code, description and valuation structure (VERIFIED). `ValuationStrpSetCode` is the set of the valuation structure (VERIFIED). Leave the consigned columns (`CreateAcctForConsTxns`, `ConsignedAcctDistBasis`) empty, as on that profile.

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len CostProfileCode=30
```
It must print `wrote ... load.zip` with 1 row in `CST_COST_PROFILE.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_COST_PROFILES --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `CST_COST_PROFILE.csv` (ONE new row; the line also prints `<VS>` when it has your prefix). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. There is no REST resource for this object (VERIFIED: GET returns HTTP 404 for the names tried: `costProfiles`). The export compare in step 1 is the proof.

## Rules and limits
- Create a NEW cost profile only; never change one assigned to items or cost organizations (it changes how live items are costed).
- Do not assign the test profile as a default or item cost profile (tasks Manage Default Cost Profiles and Manage Item Cost Profiles).
- `CostProfileCode` maximum 30 is a GUESS (an 18-character code was VERIFIED).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_CM2_CP1` on own valuation structure `GAPFILL_AB_CM2_VS1`, ProcessId 100004744525193: profiles 16 -> 17, existing changed 0.
