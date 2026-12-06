# Manage Lot and Serial Attributes Mapping (INV_MANAGE_LOT_AND_SERIAL_ATTRIBUTES_MAPPING): map a lot attributes context to an item category for an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 14 (sitting 7, AB), 2026-12-07. Version 1.0.0. Counts in the examples grow as people add records.

## What it is and when to use
A lot (or serial) attributes mapping tells Oracle which context of the lot attributes flexfield (`INV_LOT_ATTRIBUTES`) or serial attributes flexfield (`INV_SERIAL_ATTRIBUTES`) to show for an item category (or an item) in an inventory organization. One row per flexfield, organization and category or item (VERIFIED: the own organization was not in the export before).
This skill loads ONE new category mapping for YOUR OWN test inventory organization, reusing a context and a catalog category that already exist (copied from a working row). Only lots in your organization are affected, and nobody uses it. Never load a row for another organization.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows added, existing rows unchanged). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |
| `<DFF>`, `<CONTEXT>`, `<CATALOG>`, `<CATEGORY>` | copied together from ONE export row whose `ContextColumnName` is `CATEGORY`: `DescriptiveFlexfieldName`, `DescriptiveFlexContextCode`, `CatalogCode`, `ContextColumnValue` (e.g. `INV_LOT_ATTRIBUTES`, `Lot Details`, `Laptops`, `Work Laptop`, VERIFIED values in the test environment) |

Use absolute paths. On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, write paths as `E:/...` and `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses): `cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`. Skip it if you were told a sign-in is active. A sign-in lasts about an hour; on HTTP 401/403 sign in again and carry on.
Privacy: FSCR file names start with the environment name and logs name the submitting user: quote only codes, counts and ProcessIds in reports.

## Prerequisites
1. **Your own test inventory organization `<ORG>`** (its code contains `<PREFIX>`; nobody else uses it).
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode
```
Want the line `count 1 hasMore False` (VERIFIED output form). If you have none, create one with Prerequisite 1 of the gap skill `../subinventories-and-locators/SKILL.md` (same folder level as this skill; `plant_row.py` + the inventory organization CSV, VERIFIED). Run it in its own run folder.
2. **A lot attributes context and a catalog category that exist.** Copy them from a working row of the export (Step 1); no new context or category is needed.
3. **`<ORG>` has no mapping for `<DFF>` and `<CATEGORY>` yet.** Step 1 checks it.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_LOT_AND_SERIAL_ATTRIBUTES_MAPPING --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep CATEGORY
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the first line (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name.
Expected package (VERIFIED): `INV_FLEX_CONTEXT.csv` with the columns `ContextColumnName,DescriptiveFlexfieldName,OrganizationCode,ContextColumnValue,DescriptiveFlexContextCode,CatalogCode` (a few rows). The `--grep CATEGORY` prints every category mapping: pick ONE row with a `CatalogCode` and copy `<DFF>`, `<CONTEXT>`, `<CATALOG>`, `<CATEGORY>` from it exactly (spaces included). Then run `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>`: no `row:` line may show `<ORG>` with the same flexfield and category (if one does, pick another category row or stop).

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new row (replace every `<...>`):
```json
{"INV_FLEX_CONTEXT.csv": [{"ContextColumnName": "CATEGORY", "DescriptiveFlexfieldName": "<DFF>", "OrganizationCode": "<ORG>", "ContextColumnValue": "<CATEGORY>", "DescriptiveFlexContextCode": "<CONTEXT>", "CatalogCode": "<CATALOG>"}]}
```
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected (VERIFIED): `wrote .../load.zip | INV_FLEX_CONTEXT.csv: 1 row(s)  | other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code INV_MANAGE_LOT_AND_SERIAL_ATTRIBUTES_MAPPING \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last line is `IMPORT RESULT: OK (0 failed objects)`, just after a line with `Status: Completed successfully`. If FSCR stopped waiting or the connection dropped after a ProcessId was printed, do NOT import again: wait 2 minutes, then fetch the result by ProcessId:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code INV_MANAGE_LOT_AND_SERIAL_ATTRIBUTES_MAPPING --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
Step 4's compare is the final proof either way. A refusal (`Completed with errors`, `IMPORT RESULT: NOT OK`) creates nothing: read the Oracle error lines printed above it, fix one thing, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`) and import again (at most 3 tries).
The log shows `Detail Object: LotAndSerialAttributesMappingImpExp ... A total of 1 rows were processed. 0 rows of them failed` (VERIFIED).

## Step 4: Read back
Export again (the Step 1 export with `export_after` in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_LOT_AND_SERIAL_ATTRIBUTES_MAPPING --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)`. `INV_FLEX_CONTEXT.csv` shows `<ORG>` among the added rows (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS.

## Rules and limits
- Only for your own test organization. Item mappings (`ContextColumnName` `ITEM`) need an item in the organization and are not covered (GUESS: not tested).
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1`, lot attributes context of a category of an existing catalog: ProcessId 100004744557725, first try OK. Export compare: 4 -> 5 rows, added row of `GAPFILL_AB_IN6_O1`, existing changed 0, PASS.
