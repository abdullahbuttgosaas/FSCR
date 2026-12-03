---
task_code: CST_MANAGE_VALUATION_UNITS
---
# Manage Valuation Units (CST_MANAGE_VALUATION_UNITS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.1. v1.0.1: Step 1 export before the grant check; one unit per segment combination per structure, how to find a free structure; one `<TODAY>` line; command to read all rows. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A valuation unit is the level at which item costs are kept in a cost book: one combination of the segments of a valuation structure (for structure instance `COST_ORG_INV_ORG`: cost organization code and inventory organization code). Automatic structures create units by themselves; this skill adds ONE manual unit under YOUR OWN valuation structure, so no real cost profile uses it.

Use this skill to create a NEW valuation unit through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new valuation unit code: `<PREFIX>` plus a short upper-case suffix, at most 30 characters (GUESS; 18 VERIFIED) |
| `<VS>` | your own valuation structure code (Prerequisite 2) and `<VS_SET>` its set code |
| `<CO_NAME>`, `<CO_CODE>`, `<BOOK>`, `<INV>` | the cost organization name and code, one of its cost books, one of its inventory organizations (Prerequisite 1) |
| `<TYPE>` | the structure type of `<VS>` (`EXPENSE` or `ASSET`) |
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
1. **A cost organization your signed-in account may use.** Cost rows that name a cost organization are refused unless the signed-in account has a Cost Accountant data grant on it (`CostOrganizationId isn't valid`, VERIFIED in Manage Overhead Cost Element Groups). Do the Step 1 export first (this check reads its zip), then list the account's grants (prints only role and cost organization names):
```bash
python3 "<GF_SCRIPTS>/cost_org_access.py" "<FSCR>" "<RUN>/export_before/"*.zip
```
Use one listed cost organization as `<CO_NAME>`. Its code `<CO_CODE>`, books and inventory organizations are in a read-only export of task `CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS` (same export command as Step 1 with that task code, folder `<RUN>/export_rel`):
```bash
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_rel/"*.zip --rows 20
```
`ORA_CST_ACCT_COST_ORG.csv` gives `CostOrgCode` (= `<CO_CODE>`), `CostOrgName` and `MasterOrganizationCode` (= `<MASTER>`); `CST_COST_ORG_BOOK.csv` gives the book (`CostBookCode` = `<BOOK>`); `ORA_CST_COST_ORG_INV.csv` gives its inventory organizations (`OrganizationCode` = `<INV>`). `Name` in `CST_COST_ORG_BOOK.csv` is the LEDGER name; the cost organization name is `CostOrgName` in `ORA_CST_ACCT_COST_ORG.csv`. Never grant a real person access to get one (only your own test users).
2. **Your own valuation structure** `<VS>` with structure instance `COST_ORG_INV_ORG` that has NO unit yet for `<CO_CODE>-<INV>`: a structure takes only one unit per segment combination (VERIFIED refusal `CST_VUNIT_DUP_SEGMENT_E` "A segment value with the same combination already exists"). List your structures with a read-only export of task `CST_MANAGE_VALUATION_STRUCTURES` (same export command as Step 1 with that task code, folder `<RUN>/export_vs`; `inspect_export.py ... --grep <PREFIX>`), then check in the Step 1 export that `ORA_COST_VALUATION_UNIT_DETAIL.csv` has no row with your structure and `ConcatenatedSegs` `<CO_CODE>-<INV>` (`inspect_export.py ... --grep <CO_CODE>-<INV>`). If every own structure is taken, make a new one with skill `<GF_SCRIPTS>/../manage-valuation-structures/SKILL.md` (or use another `<INV>`). A structure in AUTO mode also takes a MANUAL unit (VERIFIED). Never add units to a structure that real cost profiles use.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_VALUATION_UNITS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `CST_VALUATION_UNIT.csv` (header: `Name` = cost organization name, `CostBookCode`, `ValStructureCode`, `ValUnitCode`, `SetCode`, `EffectiveStartDate`, `CalledFrom`, `ValStructureModeCode`, `ValUnitDesc`, end dates; 6 rows in our test) and `ORA_COST_VALUATION_UNIT_DETAIL.csv` (the segment values: `StructureInstanceCode`, `ConcatenatedSegs`, `ValStructureTypeCode`).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "CST_VALUATION_UNIT.csv": [
    {"Name": "<CO_NAME>", "CostBookCode": "<BOOK>", "ValStructureCode": "<VS>", "ValUnitCode": "<NAME>", "SetCode": "<VS_SET>",
     "EffectiveStartDate": "<TODAY>", "ValStructureModeCode": "MANUAL", "ValUnitDesc": "<NAME> test valuation unit",
     "EffectiveEndDate": "4712/12/31", "EffectiveEndDate1": "4712/12/31"}
  ],
  "ORA_COST_VALUATION_UNIT_DETAIL.csv": [
    {"CST_VALUATION_UNIT.Name": "<CO_NAME>", "CST_VALUATION_UNIT.CostBookCode": "<BOOK>", "CST_VALUATION_UNIT.ValStructureCode": "<VS>",
     "CST_VALUATION_UNIT.ValUnitCode": "<NAME>", "CST_VALUATION_UNIT.SetCode": "<VS_SET>", "CST_VALUATION_UNIT.EffectiveStartDate": "<TODAY>",
     "CostBookCode": "<BOOK>", "ValStructureCode": "<VS>", "StructureInstanceCode": "COST_ORG_INV_ORG",
     "ConcatenatedSegs": "<CO_CODE>-<INV>", "ValStructureTypeCode": "<TYPE>"}
  ]
}
```
`ValStructureModeCode` is `MANUAL` for a unit you add yourself (VERIFIED; `AUTO` rows are made by Oracle). `ConcatenatedSegs` is cost organization CODE, a hyphen, inventory organization code (VERIFIED, as in the existing rows). The detail row repeats the header keys with the `CST_VALUATION_UNIT.` prefix and the same values. To see every existing row (codes to copy, used values): `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 200` (`--grep` prints only rows holding your name).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len ValUnitCode=30
```
It must print `wrote ... load.zip` with 1 row in each of the two CSVs and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_VALUATION_UNITS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list ONE added row in each CSV (the script prints its codes `<VS>` and `<NAME>` together). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. There is no REST resource for this object (VERIFIED: GET returns HTTP 404 for the names tried: `costValuationUnits`, `valuationUnits`). The export compare in step 1 is the proof.

## Rules and limits
- Add units only under your own valuation structure; never under one that real cost profiles use.
- Cost organization, book and inventory organization are only referenced; nothing about them changes.
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_CM5_VU1` under own structure `GAPFILL_AB_CM2_VS1` (COMMON, EXPENSE) on the cost organization the account has a grant on, ProcessId 100004744525877: units 6 -> 7, details 6 -> 7, existing changed 0. Fresh F `GAPFILL_AB_CM5_VU2F`: try under `GAPFILL_AB_CM2_VS1` refused `CST_VUNIT_DUP_SEGMENT_E` (100004743560732, nothing created), then under own `GAPFILL_AB_CM2_VS2F` (AUTO) PASS (100004744526849).
