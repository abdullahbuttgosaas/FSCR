# Manage Intersubinventory Parameters (ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS): add a transfer parameter between two own subinventories by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 11 (sitting 6, AB), 2026-12-06. Version 1.0.4. Counts in the examples grow as people add records.

## What it is and when to use
Intersubinventory parameters say how material moves from one subinventory to another inside an organization (transfer type, transfer order required, receipt routing). One row = one (organization, from subinventory, to subinventory) pair.
This skill loads ONE new row for YOUR OWN test inventory organization through the task's FSM CSV import. An organization you created yourself for tests is used by nobody, so the row changes nothing anyone else uses. Never load it for another organization.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows are added, existing rows unchanged). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |
| `<FROM>`, `<TO>` | two subinventory codes of `<ORG>` (Prerequisite 2); the pair `<FROM>` -> `<TO>` must not have a row yet |
| `<DATE>` | today's date (your local date is fine) as `YYYY/MM/DD` |

Use absolute paths. On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, write paths as `E:/...` and `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses): `cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`. Skip it if you were told a sign-in is cached. Every command below carries `--token-cache auto --no-open-browser` (`rest_read.py` adds them). On HTTP 401/403 or a hang, sign in again (or stop and report "SIGN-IN NEEDED").
Privacy: FSCR file names start with the environment name and logs name the submitting user: quote only codes, counts and ProcessIds in reports.

## Prerequisites
1. **Your own test inventory organization `<ORG>`.**
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode
```
Want the line `count 1 hasMore False`. If you have none, create one with Prerequisite 1 of the gap skill `../subinventories-and-locators/SKILL.md` (same folder level as this skill; `plant_row.py` + the inventory organization CSV, VERIFIED). Run it in its own run folder, for example `<RUN>/org` (write `<RUN>/org` wherever that skill says `<RUN>`), to keep this run folder clean (its organization part writes `org_*` files; its subinventory part uses the same names as this skill).
2. **Two subinventories of `<ORG>`** (your own). List them:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" subinventories "q=OrganizationCode='<ORG>'" --fields SecondaryInventoryName,Description
```
If there are fewer than two, create them with the gap skill `../subinventories-and-locators/SKILL.md` (Steps 1 to 4). Pick `<FROM>` and `<TO>` now; Step 1 checks that the pair is free.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the FIRST line, because error and normal output are written in a different order (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name, so every later command stays as written. Expected package (VERIFIED): `ORA_INV_INTERSUB_PARAMETER.csv` (about 10 rows: `OrganizationCode`, `DestinationType`, `FromSubinventory`, `ToSubinventory`, `StartDate`, `EndDate`, `TransferType`, `TransferOrderRequired`, `ReceiptRouting`, `ManualReceiptExpense` and flexfield columns). The script prints every file with its row count and columns even when nothing matches; a match adds a `row:` line, and the last line counts the matches (`matching rows for '<ORG>': 0` when there is none, VERIFIED). The `row:` lines show the pairs that already exist for `<ORG>` (a `row:` line shows only the columns that have a value). Check now, before Step 2: the pair `<FROM>` -> `<TO>` must not be in them (the reverse pair `<TO>` -> `<FROM>` is a different row); if it is, pick another pair.

## Step 2: Build the row
Read the notes under the example first (they may ask for a check), then write `<RUN>/rows.json` with only your new row, replacing every `<...>`:
```json
{"ORA_INV_INTERSUB_PARAMETER.csv": [{"OrganizationCode": "<ORG>", "DestinationType": "INVENTORY", "FromSubinventory": "<FROM>",
   "ToSubinventory": "<TO>", "StartDate": "<DATE>", "TransferType": "1", "ManualReceiptExpense": "N"}]}
```
Values as in working rows of the export (VERIFIED): `DestinationType` INVENTORY, `TransferType` 1, `ManualReceiptExpense` N. **`StartDate` is required** (VERIFIED: without it the row was refused with `JBO-27014: Attribute StartDate ... is required`); dates are written `YYYY/MM/DD`.
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected (VERIFIED): `wrote .../load.zip | ORA_INV_INTERSUB_PARAMETER.csv: 1 row(s)  | other CSVs header only` (the number of spaces before `|` does not matter). Every row must contain `<PREFIX>` (here in the organization code). The builder refuses a row without it. Never import the full export (an FSM import merges by key and would re-send every existing row).

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last lines are `Request ID: ... Status: Completed successfully ...` (this line also shows `Submitted By`; quote only its Status part) and `IMPORT RESULT: OK (0 failed objects)`. If the command ends with no `process:` line and no `<RUN>/import` folder, the import never started (for example a connection time-out on the first call): wait 2 minutes, rename `<RUN>/import.out` to `import_try1.out` and run the same command again; this does not count as a try. If the connection drops or FSCR stops waiting after the import started (a ProcessId was printed), do NOT import again. There is then no `*process_log.txt` (so `check_import_log.py` fails); fetch the result by ProcessId instead:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
(VERIFIED once: `IMPORT RESULT: OK`). Step 4's compare is the final proof either way. Before a second try after a refusal, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`), so the log check reads only the new log. A refusal (`Completed with errors`, `JBO-27014: Attribute X ... is required` names the missing column) creates nothing; add that one column and try again (at most 3 tries). Seen live: `StartDate` missing (fixed as above).

## Step 4: Read back
Export again (this is the Step 1 export with `export_after` already written in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
```
Want `1` (if `0`, `<RUN>/export_after.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the FIRST line, because error and normal output are written in a different order; delete `<RUN>/export_after` and run the export again with the same name). Then:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
`RESULT: PASS (only prefix rows added, existing changed 0)` and `ORA_INV_INTERSUB_PARAMETER.csv` shows your `<ORG>` among the added rows (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS. 

## Rules and limits
- Only for your own test organization. A transfer rule between someone else's subinventories would change how their transfers are processed.
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-06; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1`, pair `GFAB1` -> `GFAB2`: try 1 (no StartDate, ProcessId 100004743578508) refused JBO-27014, nothing created; try 2 (StartDate 2026/12/06, ProcessId 100004743589048) OK. Export compare: `ORA_INV_INTERSUB_PARAMETER.csv` 9 -> 10, added row of `GAPFILL_AB_IN6_O1`, existing changed 0, PASS.
