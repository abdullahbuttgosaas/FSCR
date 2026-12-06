# Copy Inventory Organizations (ORA_RCS_COPY_INVENTORY_ORGANIZATIONS): create a new inventory organization as a copy of an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 15 (sitting 8, AB), 2026-12-07. Version 1.0.1. Counts in the worked example grow as people add records.

## What it is and when to use
The task copies an inventory organization: the new organization gets the template organization's parameters (business unit, legal entity, location, calendar, lot/serial controls and so on) under a new code and name. Its FSM CSV package is the inventory organization package (`INV_ORGANIZATION_PARAMETER.csv`, `ORA_INV_ORG_PARENT_FOR_INVORG.csv`, `ORA_INV_ITEM_ORG_PARENT_FOR_INVORG.csv`, `ORA_INV_ITEM_ORG_CHILD_FOR_INVORG.csv`, VERIFIED). This skill copies the template's row in `ORA_INV_ORG_PARENT_FOR_INVORG.csv` and changes the code, the name, the master/item definition organization (the new organization is its own item master), the Kanban card prefix (`<NEW>-`) and three flags (manufacturing plant Y, maintenance N, contract manufacturing N), VERIFIED from `plant_row.py`.
VERIFIED: only the organization and its parameters are created; the template's subinventories are NOT copied (template 4, copy 0). The screen version of the task can also copy subinventories and other setup (GUESS from Oracle's task description; not available through this CSV route as tested).
Use only one of YOUR OWN test organizations as the template, so nothing you copy belongs to someone else's live setup.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`), VERIFIED. Read-back: REST `inventoryOrganizations` and the export compare, VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<TPL>` | the template: one of YOUR OWN test inventory organizations (its code contains `<PREFIX>`) |
| `<NEW>` | the new organization code: `<PREFIX>` + a short suffix, **at most 18 characters** (17 VERIFIED; longer codes are refused by the builder) |

On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` first, write paths as `E:/...` and use `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
Skip it if you were told a sign-in is cached. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED").
Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. The template `<TPL>` exists and `<NEW>` is free:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<TPL>'" --fields OrganizationCode,ManagementBusinessUnitName,MasterOrganizationCode
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<NEW>'" --fields OrganizationCode
```
Want `count 1` for `<TPL>` (its `MasterOrganizationCode` equal to its own code: a self-master organization) and `count 0` for `<NEW>`. If you have no own organization, make one first with Prerequisite 1 of `../subinventories-and-locators/SKILL.md`.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_COPY_INVENTORY_ORGANIZATIONS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <TPL>
```
Go on only if `wc -l` prints `1` (if `0`, `grep -i error "<RUN>/export_before.out"` says why; a time-out or network error is usually temporary: delete `<RUN>/export_before` and run the block again). The inspect output must show a `row:` line for `<TPL>` under `ORA_INV_ORG_PARENT_FOR_INVORG.csv` (VERIFIED). The other three files list other organizations (about 99, 25 and 12 rows on the tested environment); they are not used.

## Step 2: Build the row and the package
```bash
cd "<RUN>"
python3 -I "<GF_SCRIPTS>/plant_row.py" "$(ls "<RUN>/export_before/"*.zip)" <NEW> "<RUN>/rows.json" --template <TPL>
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "$(ls "<RUN>/export_before/"*.zip)" --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected (VERIFIED): `template <TPL> | candidates [...] | new <NEW> | wrote ...rows.json`, then `wrote ... | ORA_INV_ORG_PARENT_FOR_INVORG.csv: 1 row(s)  | other CSVs header only`. `plant_row.py` copies the template row, sets code and name to `<NEW>`, makes `<NEW>` its own master and item definition organization, sets the Kanban card prefix to `<NEW>-` and the three flags named above, and leaves out the template's expired-lot quarantine columns (they name the template's own subinventory). If it prints `STOP`, `<NEW>` is longer than 18 characters, or `<TPL>` is not a usable self-master organization in this export.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_RCS_COPY_INVENTORY_ORGANIZATIONS \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it). Success (VERIFIED): `Detail Object: InventoryOrganizationMaster ... A total of 1 rows were processed. 0 rows of them failed` and `IMPORT RESULT: OK (0 failed objects)`; three other detail objects with 0 rows are listed too (normal).
If the connection drops after the import started, do NOT import again: wait 2 minutes and run the `<NEW>` check of the Prerequisites (`count 1` means it worked). A refusal shows `Completed with errors` with a message; nothing is created. Fix one thing and try again (at most 3 tries).

## Step 4: Read back
1. REST:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<NEW>'" --fields OrganizationId,OrganizationCode,ManagementBusinessUnitName,MasterOrganizationCode
```
Want `count 1`, the same business unit as `<TPL>` and `MasterOrganizationCode` = `<NEW>` (VERIFIED).
2. Export again (the Step 1 export with `export_after` in place of `export_before`, in the folder and the `.out` file; if `wc -l` prints `0`, use the same retry as in Step 1: delete `<RUN>/export_after` and run it again) and compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `RESULT: PASS (only prefix rows added, existing changed 0)`; `ORA_INV_ORG_PARENT_FOR_INVORG.csv` has one row more and the code list names `<NEW>` and `<NEW>-` (the Kanban card prefix), VERIFIED. `rows added N` counts every `<PREFIX>` row that is new or different, so N can be larger than the one new row. The list can also name other `<PREFIX>` organizations that you or other testers changed meanwhile (VERIFIED: an own organization whose source was set in between was listed); that is still a PASS. The other three files do not change.

## Rules and limits
- Template: only your own `<PREFIX>` organization. New organizations only: never send an existing organization's row (an FSM import merges by code and would update it). Never import the full export.
- `<NEW>` at most 18 characters (builder limit; 17 VERIFIED).
- An inventory organization cannot be deleted later (GUESS from Oracle's documentation: it can only be given an end date or inactive status); make only the ones you need.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own test: template `GAPFILL_AB_IN6_O1` -> new `GAPFILL_AB_IN8_C1`: ProcessId 100004744557943, first try OK, 1 row. REST: `count 1`, business unit as the template, own master. Export compare PASS (`ORA_INV_ORG_PARENT_FOR_INVORG.csv` 37 -> 38). Subinventories: template 4, copy 0.
