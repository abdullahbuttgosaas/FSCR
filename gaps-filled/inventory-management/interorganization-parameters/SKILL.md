# Manage Interorganization Parameters (INV_MANAGE_INTERORGANIZATION_PARAMETERS): add a shipping network between two own organizations by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 13 (sitting 7, AB), 2026-12-07. Version 1.0.1. Counts in the examples grow as people add records.

## What it is and when to use
Interorganization parameters (the shipping network) say that one inventory organization can ship to another: transfer type (direct or in transit), unit of measure, whether a transfer order is needed, and other defaults. One row per pair `From -> To` (VERIFIED: the pair was not in the export before).
This skill loads ONE new direct shipping network between TWO of YOUR OWN test inventory organizations. Both are used by nobody, so nothing anyone else uses changes. Never load a pair that names another organization.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows added, existing rows unchanged). VERIFIED. No REST resource was found (`interorganizationParameters` and `shippingNetworks` return HTTP 404, VERIFIED 2026-12-07).

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<FROM_ORG>` | YOUR OWN test inventory organization that ships; its code contains `<PREFIX>` |
| `<TO_ORG>` | ANOTHER of YOUR OWN test inventory organizations that receives; its code contains `<PREFIX>` |

Use absolute paths. On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, write paths as `E:/...` and `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses): `cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`. Skip it if you were told a sign-in is active. A sign-in lasts about an hour; on HTTP 401/403 sign in again and carry on.
Privacy: FSCR file names start with the environment name and logs name the submitting user: quote only codes, counts and ProcessIds in reports.

## Prerequisites
1. **Your own test inventory organization `<FROM_ORG>`** (its code contains `<PREFIX>`; nobody else uses it).
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<FROM_ORG>'" --fields OrganizationId,OrganizationCode
```
Want the line `count 1 hasMore False` (VERIFIED output form). If you have none, create one with Prerequisite 1 of the gap skill `../subinventories-and-locators/SKILL.md` (same folder level as this skill; `plant_row.py` + the inventory organization CSV, VERIFIED). Run it in its own run folder.
2. **A second own test inventory organization `<TO_ORG>`** (its code contains `<PREFIX>`; nobody else uses it).
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<TO_ORG>'" --fields OrganizationId,OrganizationCode
```
Want the line `count 1 hasMore False` (VERIFIED output form). If you have none, create one with Prerequisite 1 of the gap skill `../subinventories-and-locators/SKILL.md` (same folder level as this skill; `plant_row.py` + the inventory organization CSV, VERIFIED). Run it in its own run folder.
3. **No shipping network `<FROM_ORG> -> <TO_ORG>` yet.** Step 1 checks it.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_INTERORGANIZATION_PARAMETERS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <FROM_ORG>
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the first line (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name.
Expected package (VERIFIED): `INV_INTERORGANIZATION_PARAMETER.csv` (about 20 rows; columns such as `FromOrganizationCodeRef`, `ToOrganizationCodeRef`, `IntransitType`, `UnitOfMeasure`, `TransferOrderRequired`, `FillKillInvToLookup`, plus account and descriptive flexfield columns). No `row:` line may have `<FROM_ORG>` as `FromOrganizationCodeRef` together with `<TO_ORG>` as `ToOrganizationCodeRef`: if one does, stop (a load would update it). The unit of measure `Each` must appear in the `UnitOfMeasure` column of the export rows (VERIFIED; check with `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep Each`, which must print `row:` lines); if it does not, use a value that does.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new row (replace every `<...>`):
```json
{"INV_INTERORGANIZATION_PARAMETER.csv": [{"FromOrganizationCodeRef": "<FROM_ORG>", "UnitOfMeasure": "Each", "ToOrganizationCodeRef": "<TO_ORG>",
  "IntransitType": "1", "ManualReceiptExpense": "N", "TransferOrderRequired": "N", "FillKillInvToLookup": "ORG_LEVEL", "FillKillExpToLookup": "ORG_LEVEL"}]}
```
`IntransitType` 1 = direct transfer (no in-transit stock, so no in-transit or payables/receivables accounts are needed; VERIFIED: loaded first try with no account column). The other values are those of a working direct row of the export.
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected (VERIFIED): `wrote .../load.zip | INV_INTERORGANIZATION_PARAMETER.csv: 1 row(s)  | other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code INV_MANAGE_INTERORGANIZATION_PARAMETERS \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last line is `IMPORT RESULT: OK (0 failed objects)`, just after a line with `Status: Completed successfully`. If FSCR stopped waiting or the connection dropped after a ProcessId was printed, do NOT import again: wait 2 minutes, then fetch the result by ProcessId:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code INV_MANAGE_INTERORGANIZATION_PARAMETERS --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
Step 4's compare is the final proof either way. A refusal (`Completed with errors`, `IMPORT RESULT: NOT OK`) creates nothing: read the Oracle error lines printed above it, fix one thing, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`) and import again (at most 3 tries).

## Step 4: Read back
Export again (the Step 1 export with `export_after` in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code INV_MANAGE_INTERORGANIZATION_PARAMETERS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)`. `INV_INTERORGANIZATION_PARAMETER.csv` shows one added row naming `<FROM_ORG>` and `<TO_ORG>` (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS.

## Rules and limits
- Only between your own test organizations. A network that names a real organization lets material move to or from it; that is not covered by this skill.
- In-transit networks (`IntransitType` 2) need accounts and are not covered (GUESS: not tested).
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own organizations `GAPFILL_AB_IN6_O1 -> GAPFILL_AB_IN6_O2`, direct, unit Each: ProcessId 100004743590414, first try OK. Export compare: 20 -> 21 rows, added row naming both, existing changed 0, PASS.
