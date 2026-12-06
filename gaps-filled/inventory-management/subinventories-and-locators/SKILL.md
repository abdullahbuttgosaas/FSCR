# Manage Subinventories and Locators (INV_MANAGE_SUBINVENTORIES_AND_LOCATORS): create a new subinventory by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 11 (sitting 6, AB), 2026-12-06. Version 1.0.6. Counts in the examples grow as people add records.

## What it is and when to use
A subinventory is a storage area inside an inventory organization (optionally with locators: rows, racks, bins). Use this skill to create ONE new subinventory (no locator control) in YOUR OWN test inventory organization through the task's FSM CSV import. It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare and REST `subinventories`. VERIFIED.

**Naming rule (decision AB, 2026-12-06):** the subinventory code (`SecondaryInventoryName`) is at most **10 characters** (VERIFIED in the export), so it cannot hold a long test prefix. Use a short code (for example `GF` + your initials + a number, e.g. `GFAB1`) and put your full prefix name in the **Description** (e.g. `<PREFIX>SUB1 test subinventory`). Create it only in your OWN test organization, so the short code can never collide with a real subinventory.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code (Prerequisite 1); it must contain `<PREFIX>` |
| `<SUB>` | your new subinventory code, at most 10 characters, not yet used in `<ORG>` |
| `<DESC>` | `<PREFIX>` + a short name + ` test subinventory` |

Use absolute paths. On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, write paths as `E:/...` and `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses): `cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`. Skip it if you were told a sign-in is cached. Every command below carries `--token-cache auto --no-open-browser` (`rest_read.py` adds them). On HTTP 401/403 or a hang, sign in again (or stop and report "SIGN-IN NEEDED").
Privacy: FSCR file names start with the environment name, and logs and script output (paths printed by the builder and the compare, the `Submitted By` line) can name the environment or a user: quote only codes, counts and ProcessIds in reports, never raw output.

## Prerequisites
1. **Your own test inventory organization `<ORG>`.** Check it:
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode
```
Want `count 1`. If you have none, create one (a new organization is permanent but nobody uses it; VERIFIED 2026-12-06). The first line makes sure `<RUN>` exists (another skill may send you here with a new run folder such as `<RUN>/org`):
```bash
mkdir -p "<RUN>" && cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_INVENTORY_ORGANIZATIONS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/org_export" --token-cache auto --no-open-browser > "<RUN>/org_export.out" 2>&1
ls "<RUN>/org_export/"*.zip | wc -l
```
Go on only if it prints `1`. If `0`, `<RUN>/org_export.out` says why (look for an `error` line, it can be the first line; a time-out or `StatusCode: (no result yet)` is usually temporary): delete `<RUN>/org_export` and run the export again with the same name. Then:
```bash
cd "<FSCR>"
python3 -I "<GF_SCRIPTS>/plant_row.py" "<RUN>/org_export/"*.zip <ORG> "<RUN>/org_rows.json"
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/org_export/"*.zip --rows "<RUN>/org_rows.json" --prefix <PREFIX> --out "<RUN>/org.zip"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code INV_MANAGE_INVENTORY_ORGANIZATIONS \
  --zip-file "<RUN>/org.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/org_import" --token-cache auto --no-open-browser > "<RUN>/org_import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/org_import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/org_import/"*process_log.txt
```
The number after `process:` is the organization import's **ProcessId** (keep it). If the connection drops after the import started (a ProcessId was printed), do NOT import again: wait 2 minutes and run the first check again (`count 1` means it worked). If there is no `process:` line and no `<RUN>/org_import` folder, the import never started: rename `<RUN>/org_import.out` to `org_import_try1.out` and run the import line again. Then run the first check again: want `count 1` and note the `OrganizationId`. `<ORG>` at most 18 characters. `plant_row.py` copies a working self-master organization row of the export (location, business unit, legal entity, calendar stay as in that row). It picks that template row itself, leaves out the template's expired-lot quarantine columns (`ExpiredLot...`, `ExpiredSubinventorySIN`: they name the template's own subinventory; VERIFIED offline 2026-12-06 after a tester found them copied), sets the organization name equal to `<ORG>`, and prints `template ... | new <ORG> | wrote ...`. Success: `IMPORT RESULT: OK (0 failed objects)` with `Total Objects Succeeded: 4` (the organization and its 3 linked objects; only 1 data row is processed, VERIFIED); then the check above gives `count 1`.
2. **`<SUB>` is free in `<ORG>`:**
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" subinventories "q=OrganizationCode='<ORG>'" --fields SecondaryInventoryName,Description,LocatorControl
```
`<SUB>` must not be listed. (`LocatorControl` `1` means no locators; other skills that need a subinventory without locators can read it from this same command.) A new organization has `count 0` (VERIFIED); an own organization you reuse may already list other testers' codes, which is normal.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_SUBINVENTORIES_AND_LOCATORS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
Exactly one `*.zip` (if none, delete `<RUN>/export_before` and run the same export again with the same folder name, so later commands stay as written). Expected package (VERIFIED): `INV_INVENTORY_SUBINVENTORY.csv` (about 330 rows), `INV_INVENTORY_SUBINVENTORY_TRANSLATION.csv` (same count), `INV_ITEM_LOCATOR.csv`, `INV_ITEM_SUBINVENTORY.csv`, `ORA_INV_SUBINVENTORY_LOCATOR.csv`, `ORA_INV_SUBINV_SOURCE.csv`, `INV_INVENTORY_LOCATOR.csv` (may have 0 rows), plus `ASM_SETUP_CSV_METADATA.xml`. The script prints every file with its row count and columns; `row:` lines show rows that contain `<ORG>` (your earlier subinventories, if any). `<SUB>` must not be among them. Each subinventory shows up twice (its row and its translation row), so the last line `matching rows for '<ORG>': N` is twice the number of subinventories; `0` for a new organization.

## Step 2: Build the rows
Write `<RUN>/rows.json` with any editor or a shell here-document, replacing every `<...>` by your value (only your new rows; the values are those of a working subinventory without locator control, VERIFIED):
```json
{"INV_INVENTORY_SUBINVENTORY.csv": [{"SecondaryInventoryName": "<SUB>", "OrganizationCode": "<ORG>", "Description": "<DESC>",
   "LocatorType": "1", "QuantityTracked": "1", "AssetInventory": "1", "DepreciableFlag": "2", "SubinventoryType": "1",
   "StatusCode": "Active", "PlanningLevel": "2", "DefaultCountTypeCode": "4", "StructureInstanceCode": "PREDEF_STOCK_LOCATOR_STRUCT_IN",
   "FillKillToLookup": "NEXT_LEVEL", "CountMethod": "COUNT", "OracleHealthLocation": "N", "NumberOfBins": "1"}],
 "INV_INVENTORY_SUBINVENTORY_TRANSLATION.csv": [{"INV_INVENTORY_SUBINVENTORY.SecondaryInventoryName": "<SUB>",
   "INV_INVENTORY_SUBINVENTORY.OrganizationCode": "<ORG>", "Description": "<DESC>", "Language": "US", "SourceLang": "US", "SubinventoryName": "<SUB>"}]}
```
`LocatorType` 1 = no locator control; `StatusCode` Active is a seeded material status. If your environment uses another base language than `US`, use it for `Language`/`SourceLang` (GUESS; only US tested). Two subinventories = two rows in each list. Then:
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected: `wrote .../load.zip | INV_INVENTORY_SUBINVENTORY.csv: 1 row(s), INV_INVENTORY_SUBINVENTORY_TRANSLATION.csv: 1 row(s)  | other CSVs header only` (the number of spaces before `|` may differ; VERIFIED with 1 and with 2 rows each). Every row must contain `<PREFIX>` (here in `OrganizationCode` and `Description`).

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code INV_MANAGE_SUBINVENTORIES_AND_LOCATORS \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it). Success (VERIFIED): the last two lines are `Request ID: ... Status: Completed successfully ...` (this line also shows `Submitted By`; quote only its Status part) and `IMPORT RESULT: OK (0 failed objects)` (earlier `Status: In progress` lines are normal). `Total Objects for External Loading: 0` is normal; `Total Objects Succeeded` gives the object count (6 for one subinventory). If the command ends with no `process:` line and no `<RUN>/import` folder, the import never started: wait 2 minutes, rename `<RUN>/import.out` to `import_try1.out` and run it again (not a try). Before a real second try (after a refusal), rename `<RUN>/import` to `import_try1` so the log check reads only the new log. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4. A refusal (`Completed with errors`, a `JBO-` message) creates nothing; fix one thing and try again (at most 3 tries).

## Step 4: Read back
1. REST: the Prerequisite 2 command again (it works from any folder) → your `<SUB>` with `<DESC>` (your `<SUB>` must be among the listed rows; the count grows with every tester, VERIFIED).
2. Export again (the Step 1 export with `export_after` in BOTH places, the folder and the `.out` file; no need to run `inspect_export.py` again):
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_SUBINVENTORIES_AND_LOCATORS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
```
Want `1` (if `0`, delete `<RUN>/export_after` and run it again with the same name). Then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
`RESULT: PASS (only prefix rows added, existing changed 0)` (VERIFIED: the subinventory and translation files each gain your rows; the list after `rows added N` shows the `<PREFIX>` codes found in those rows, here your organization code (VERIFIED: `['GAPFILL_AB_IN6_O1']`), not the short `<SUB>` code; other testers' prefix rows may show up too, still a PASS).

## Rules and limits
- Only in your own test organization; never add a subinventory to someone else's organization (it would show up in their transactions and counts).
- New records only; never edit or delete an existing record and never import the full export (an FSM import merges by key). The builder writes only your rows.
- Subinventories cannot be deleted (GUESS: only disabled with `DisableDate`); keep them unused.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-06; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1` (ProcessId 100004743578429, 4 objects OK). Subinventories `GFAB1` (`GAPFILL_AB_IN6_SUB1 test subinventory`) and `GFAB2` (`GAPFILL_AB_IN6_SUB2 test subinventory`): ProcessId 100004743578466, 6 objects OK first try; REST `subinventories` count 2.
