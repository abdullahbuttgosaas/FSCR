# Associate Expired Lot Subinventories and Locators with Inventory Organizations (ORA_RCS_ASSOCIATE_EXPIRED_LOT_SUBINVLOC_WITH_INVENTORY_ORGANIZATIONS): set the expired-lot quarantine subinventory of an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 12 (sitting 6, AB), 2026-12-06. Version 1.0.5. Counts in the examples grow as people add records.

## What it is and when to use
An organization can name a quarantine subinventory (and locator) where expired lots are moved. This is a field of the organization parameters (REST `invOrgParameters`: `ExpiredLotQuarantineSubinventory`), set per organization. The task's CSV sets it.
This skill loads ONE new row for YOUR OWN test inventory organization through the task's FSM CSV import. An organization you created yourself for tests is used by nobody, so the row changes nothing anyone else uses. Never load it for another organization.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows are added, existing rows unchanged), plus the REST read of the organization parameters in Step 4. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |
| `<SUB>` | a subinventory of `<ORG>` (Prerequisite 2) |

Use absolute paths. On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, write paths as `E:/...` and `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses): `cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`. Skip it if you were told a sign-in is cached. Every command below carries `--token-cache auto --no-open-browser` (`rest_read.py` adds them). On HTTP 401/403 or a hang, sign in again (or stop and report "SIGN-IN NEEDED").
Privacy: FSCR file names start with the environment name, and logs and script output (paths printed by the builder and the compare, the `Submitted By` line) can name the environment or a user: quote only codes, counts and ProcessIds in reports, never raw output.

## Prerequisites
1. **Your own test inventory organization `<ORG>`.**
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode
```
Want the line `count 1 hasMore False`. If you have none, create one with Prerequisite 1 of the gap skill `../subinventories-and-locators/SKILL.md` (same folder level as this skill; `plant_row.py` + the inventory organization CSV, VERIFIED). Run it in its own run folder, for example `<RUN>/org` (write `<RUN>/org` wherever that skill says `<RUN>`; its create block starts with `mkdir -p`, so the folder is made for you), to keep this run folder clean (its organization part writes `org_*` files; its subinventory part uses the same names as this skill).
2. **A subinventory `<SUB>` of `<ORG>`** (not locator controlled):
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" subinventories "q=OrganizationCode='<ORG>'" --fields SecondaryInventoryName,LocatorControl
```
Pick a `<SUB>` with `LocatorControl` `1` (no locators; VERIFIED for subinventories made by the gap skill). If there is none, create one with `../subinventories-and-locators/SKILL.md` (its Prerequisite 2 and Steps 1 to 4) in its own run folder, for example `<RUN>/sub` (first `mkdir -p "<RUN>/sub"`; write `<RUN>/sub` wherever that skill says `<RUN>`; both skills use the same file names). Afterwards run the command above again: your new `<SUB>` must show `LocatorControl` `1`. There, its `<SUB>` is the new code (at most 10 characters, for example `GFAB6`) and its `<DESC>` a description starting with `<PREFIX>`; that new code is then your `<SUB>` here.
3. **`<ORG>` has no quarantine subinventory yet** (one per organization; a second load would change your value). Read its parameters, with the `OrganizationId` that the Prerequisite 1 check prints (run that check again if you just created the organization; keep the id for Step 4):
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" "inventoryOrganizations/<OrganizationId>/child/invOrgParameters" --fields ExpiredLotQuarantineSubinventory,ExpiredLotQuarantineLocator
```
Want `ExpiredLotQuarantineSubinventory` None (VERIFIED for a new organization).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_EXPIRED_LOT_SUBINVLOC_WITH_INVENTORY_ORGANIZATIONS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the FIRST line, because error and normal output are written in a different order (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name, so every later command stays as written. Expected package (VERIFIED): `ORA_RCS_EXPIRED_LOT_SUBINVLOC_FOR_INVENTORY_ORGANIZATIONS.csv` with columns `OrganizationCode`, `ExpiredLotSubinventory`, `ExpiredSubinventorySIN`, `ExpiredLotLocation`; it lists only organizations that have a quarantine subinventory (0 rows before the first gap load on the tested environment; more now, because every tester adds one, VERIFIED). The script prints every file with its row count and columns even when nothing matches; a match adds a `row:` line, and the last line counts the matches (`matching rows for '<ORG>': 0` when there is none, VERIFIED). No `row:` line may show `<ORG>` (one row per organization): if one does, stop and do not import, because a load would update that existing row, not add one.

## Step 2: Build the row
Read the note under the example first, then write `<RUN>/rows.json` with only your new row, replacing every `<...>`:
```json
{"ORA_RCS_EXPIRED_LOT_SUBINVLOC_FOR_INVENTORY_ORGANIZATIONS.csv": [{"OrganizationCode": "<ORG>", "ExpiredLotSubinventory": "<SUB>"}]}
```
Only these two columns were sent (VERIFIED). `ExpiredLotLocation` would name a locator of a locator-controlled subinventory (GUESS, not tested); leave it out for a subinventory without locators.
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected (VERIFIED): `wrote .../load.zip | ORA_RCS_EXPIRED_LOT_SUBINVLOC_FOR_INVENTORY_ORGANIZATIONS.csv: 1 row(s)  | other CSVs header only` (the number of spaces before `|` does not matter). Every row must contain `<PREFIX>` (here in the organization code). The builder refuses a row without it. Never import the full export (an FSM import merges by key and would re-send every existing row).

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_EXPIRED_LOT_SUBINVLOC_WITH_INVENTORY_ORGANIZATIONS \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last lines are `Request ID: ... Status: Completed successfully ...` (this line also shows `Submitted By`; quote only its Status part) and `IMPORT RESULT: OK (0 failed objects)`, with `Total Objects Succeeded: 1` (VERIFIED). If the command ends with no `process:` line and no `<RUN>/import` folder, the import never started (for example a connection time-out on the first call): wait 2 minutes, rename `<RUN>/import.out` to `import_try1.out` and run the same command again; this does not count as a try. If the connection drops or FSCR stops waiting after the import started (a ProcessId was printed), do NOT import again. There is then no `*process_log.txt` (so `check_import_log.py` fails); fetch the result by ProcessId instead:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_RCS_ASSOCIATE_EXPIRED_LOT_SUBINVLOC_WITH_INVENTORY_ORGANIZATIONS --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
(VERIFIED once: `IMPORT RESULT: OK`). Step 4's compare is the final proof either way. Before a second try after a refusal, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`), so the log check reads only the new log. A refusal (`Completed with errors`, `JBO-27014: Attribute X ... is required` names the missing column) creates nothing; add that one column and try again (at most 3 tries). Usually the import finishes inside the wait (VERIFIED). It can take longer than the 900-second wait (it did once: FSCR stopped waiting with `ProcessCompletedFlag: False`); then the result is fetched later by ProcessId with FSCR `get_setup_task_csv_import_result.py --task-code <task> --process-id <ProcessId> --wait-seconds 240 --output <RUN>/import/recovered_process_log.txt --token-cache auto --no-open-browser` (VERIFIED: `IMPORT RESULT: OK`). Never import again in that case.

## Step 4: Read back
Export again (this is the Step 1 export with `export_after` already written in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_EXPIRED_LOT_SUBINVLOC_WITH_INVENTORY_ORGANIZATIONS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
```
Want `1` (if `0`, `<RUN>/export_after.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the FIRST line, because error and normal output are written in a different order; delete `<RUN>/export_after` and run the export again with the same name). Then:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
`RESULT: PASS (only prefix rows added, existing changed 0)` and `ORA_RCS_EXPIRED_LOT_SUBINVLOC_FOR_INVENTORY_ORGANIZATIONS.csv` shows your `<ORG>` among the added rows (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS. Also read the organization parameters again (Prerequisite 3): `ExpiredLotQuarantineSubinventory` = `<SUB>` (VERIFIED).

## Rules and limits
- Only for your own test organization. Setting it on a real organization would send that organization's expired lots to another subinventory.
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-06; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1`, subinventory `GFAB2`: ProcessId 100004743589389 (FSCR stopped waiting; result fetched by ProcessId: OK, 1 object). Export compare: 0 -> 1 row, added row of `GAPFILL_AB_IN6_O1`, existing changed 0, PASS. REST `invOrgParameters`: `ExpiredLotQuarantineSubinventory` `GFAB2`.
