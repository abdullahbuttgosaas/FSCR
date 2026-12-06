# Manage Inventory Business Event Configurations (ORA_MANAGE_INVENTORY_BUSINESS_EVENT_CONFIGURATIONS): publish one inventory business event for an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 13 (sitting 7, AB), 2026-12-07. Version 1.0.0. Counts in the examples grow as people add records.

## What it is and when to use
A business event configuration says, per inventory organization and event type (pick confirm, transfer order, inbound ASN, ...), whether Oracle publishes that business event (`PublishCode` Y). An organization has no row until one is loaded (VERIFIED: the own organization was not in the export before).
This skill loads ONE new row for YOUR OWN test inventory organization. The organization is used by nobody, so publishing an event for it changes nothing anyone else uses. Never load a row for another organization (that would switch event publishing for real transactions).
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows added, existing rows unchanged) and the REST resource `inventoryBusinessEventConfigurations`. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |
| `<EVENT_TYPE>`, `<EVENT_NAME>` | an event type and its event name, copied as a pair from one row of YOUR export (Step 1), e.g. `ORA_PICK_CONFIRM` and `ORA_PICK_CONFIRM_EVENT` (VERIFIED pair) |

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
2. **`<ORG>` has no row for `<EVENT_TYPE>` yet.** Step 1 checks it.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_MANAGE_INVENTORY_BUSINESS_EVENT_CONFIGURATIONS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the first line (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name.
Expected package (VERIFIED): `ORA_INVENTORY_BUSINESS_EVENT_CONFIGURATION.csv` with the columns `EventType,OrganizationCode,EventName,PublishCode` (a few rows). Pick `<EVENT_TYPE>` and `<EVENT_NAME>` as a pair from one existing row (see the sample rows the script prints; run it again without `--grep` to see them). No `row:` line may show `<ORG>` with the same `EventType`: if one does, choose another event type pair or stop.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new row (replace every `<...>`):
```json
{"ORA_INVENTORY_BUSINESS_EVENT_CONFIGURATION.csv": [{"EventType": "<EVENT_TYPE>", "OrganizationCode": "<ORG>", "EventName": "<EVENT_NAME>", "PublishCode": "Y"}]}
```
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected (VERIFIED): `wrote .../load.zip | ORA_INVENTORY_BUSINESS_EVENT_CONFIGURATION.csv: 1 row(s)  | other CSVs header only` (the number of spaces before `|` does not matter). The builder refuses a row without `<PREFIX>` (here in the organization code).

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_MANAGE_INVENTORY_BUSINESS_EVENT_CONFIGURATIONS \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last line is `IMPORT RESULT: OK (0 failed objects)`, just after a line with `Status: Completed successfully`. If FSCR stopped waiting or the connection dropped after a ProcessId was printed, do NOT import again: wait 2 minutes, then fetch the result by ProcessId:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_MANAGE_INVENTORY_BUSINESS_EVENT_CONFIGURATIONS --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
Step 4's compare is the final proof either way. A refusal (`Completed with errors`, `IMPORT RESULT: NOT OK`) creates nothing: read the Oracle error lines printed above it, fix one thing, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`) and import again (at most 3 tries).

## Step 4: Read back
Export again (the Step 1 export with `export_after` in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_MANAGE_INVENTORY_BUSINESS_EVENT_CONFIGURATIONS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)`. `ORA_INVENTORY_BUSINESS_EVENT_CONFIGURATION.csv` shows `<ORG>` among the added rows (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS.
Then read it by REST:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryBusinessEventConfigurations "q=OrganizationCode='<ORG>'" --fields OrganizationCode,EventTypeCode,EventCode,PublishEventCode
```
Want `count 1` (or one more than before, if `<ORG>` already had other event rows) with your `EventTypeCode`, `EventCode` and `PublishEventCode` `Y` (VERIFIED: REST names the columns `EventTypeCode`, `EventCode`, `PublishEventCode`).

## Rules and limits
- Only for your own test organization. Business events of a real organization feed integrations; switching them is not covered by this skill.
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1`, event `ORA_PICK_CONFIRM` / `ORA_PICK_CONFIRM_EVENT`, PublishCode Y: ProcessId 100004743591498, first try OK. Export compare: 3 -> 4 rows, added row of `GAPFILL_AB_IN6_O1`, existing changed 0, PASS. REST `inventoryBusinessEventConfigurations`: count 1, PublishEventCode Y.
