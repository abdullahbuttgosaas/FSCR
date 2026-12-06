# Associate Customer with Inventory Organization (ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION): link a test customer account to an own organization for internal transfers by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 13 (sitting 7, AB), 2026-12-07. Version 1.0.2. Counts in the examples grow as people add records.

## What it is and when to use
For internal material transfers Oracle needs to know which customer account stands for a receiving inventory organization. This task links ONE customer account to ONE inventory organization (`InternalCustomerFlag` Y). An organization has no link until one is loaded (VERIFIED). The link is stored with the organization; the customer account itself is not changed (VERIFIED: its `LastUpdateDate` was the same before and after the load).
This skill links a TEST customer account that is linked to no organization to YOUR OWN test inventory organization. Never link a real customer, and never load a row for another organization.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows added, existing rows unchanged) and a REST read of the customer account (unchanged). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |
| `<ACCOUNT>` | the account number of a TEST customer account of an ORGANIZATION (company) party (Prerequisite 2); the worked example accounts are already linked, do not reuse them |
| `<PARTY>` | that account's customer name, exactly as REST gives it (`CustomerName`) |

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
2. **A test customer account, linked to no organization.** No REST resource creates customer accounts (`customerAccounts` returns HTTP 404, VERIFIED); use a test account your team made (a test prefix such as `FSCRT_` or `<PREFIX>` in its name) or the account number you were given. The account's customer must be an ORGANIZATION (a company name), not a person: a person-type account was refused with `Valid PartyId is not available so skipping the row` (VERIFIED in a fresh test); two company-type test accounts worked (VERIFIED). List candidates (read only):
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" receivablesCustomerAccountActivities "q=CustomerName LIKE 'FSCRT%'" limit=20 --fields AccountNumber,CustomerName
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" receivablesCustomerAccountActivities "q=AccountNumber='<ACCOUNT>'" --fields AccountNumber,CustomerName,LastUpdateDate > "<RUN>/customer_before.txt"; cat "<RUN>/customer_before.txt"
```
Want `count 1` for your `<ACCOUNT>`; `<PARTY>` is its `CustomerName` (copy it exactly, spaces included). If every listed account is a person or is already linked (Step 1 shows the links), search other team test names the same way (for example `"q=CustomerName LIKE 'ZZ_TEST%'"`; a company-type test account found this way worked, VERIFIED in re-test R) or ask for an account number; REST shows no party type, so judge company or person by the name. Keep `customer_before.txt` for Step 4. Step 1 checks that the account is linked to no organization.
3. **`<ORG>` has no customer link yet** (one per organization). Step 1 checks it.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the first line (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name.
Expected package (VERIFIED): `ORA_RCS_CUSTOMER_AS_ORGANIZATION_FOR_INTERNAL_MATERIAL_TRANSFER.csv` with the columns `OrganizationCode,InternalCustomerFlag,PartyName,CustomerAccountNumber` (one row per linked organization). The last line must say `matching rows for '<ORG>': 0`. Then check the account too: `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ACCOUNT>` must print no `row:` line whose `CustomerAccountNumber` is `<ACCOUNT>` (choose another account if it does).

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new row (replace every `<...>`):
```json
{"ORA_RCS_CUSTOMER_AS_ORGANIZATION_FOR_INTERNAL_MATERIAL_TRANSFER.csv": [{"OrganizationCode": "<ORG>", "InternalCustomerFlag": "Y", "PartyName": "<PARTY>", "CustomerAccountNumber": "<ACCOUNT>"}]}
```
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected (VERIFIED): `wrote .../load.zip | ORA_RCS_CUSTOMER_AS_ORGANIZATION_FOR_INTERNAL_MATERIAL_TRANSFER.csv: 1 row(s)  | other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last line is `IMPORT RESULT: OK (0 failed objects)`, just after a line with `Status: Completed successfully`. If FSCR stopped waiting or the connection dropped after a ProcessId was printed, do NOT import again: wait 2 minutes, then fetch the result by ProcessId:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
Step 4's compare is the final proof either way. A refusal (`Completed with errors`, `IMPORT RESULT: NOT OK`) creates nothing (for this task `check_import_log.py` may print an empty `Message Text:`; read the reason with `grep -o "Valid PartyId[^.]*\|Message Text:[^\]\{0,200\}" "<RUN>/import/"*process_log.txt`; `Valid PartyId is not available` means a person-type account: choose a company-type account, VERIFIED): read the Oracle error lines printed above it, fix one thing, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`) and import again (at most 3 tries).
The log shows `Detail Object: CustomerOrganization ... A total of 1 rows were processed. 0 rows of them failed` (VERIFIED).

## Step 4: Read back
Export again (the Step 1 export with `export_after` in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)`. `ORA_RCS_CUSTOMER_AS_ORGANIZATION_FOR_INTERNAL_MATERIAL_TRANSFER.csv` shows `<ORG>` among the added rows (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS.
Then prove the customer account did not change:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" receivablesCustomerAccountActivities "q=AccountNumber='<ACCOUNT>'" --fields AccountNumber,CustomerName,LastUpdateDate > "<RUN>/customer_after.txt"; diff "<RUN>/customer_before.txt" "<RUN>/customer_after.txt" && echo CUSTOMER UNCHANGED
```
Want `CUSTOMER UNCHANGED` (VERIFIED).

## Rules and limits
- Only your own test organization and a test customer account. Linking a real customer would make it the internal customer of that organization; that is not covered by this skill.
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1` linked to the team test account `22050`: ProcessId 100004743591567, first try OK. Export compare: 1 -> 2 rows, added row of `GAPFILL_AB_IN6_O1`, existing changed 0, PASS. Customer account `LastUpdateDate` the same before and after.
