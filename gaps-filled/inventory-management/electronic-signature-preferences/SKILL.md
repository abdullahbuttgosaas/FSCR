# Configure Electronic Signature Preferences (ORA_EDR_ELECTRONIC_SIGN_PREF): add electronic signature preferences for an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 13 (sitting 7, AB), 2026-12-07. Version 1.0.0. Counts in the examples grow as people add records.

## What it is and when to use
Electronic signature preferences say, per inventory organization and transaction type (lot update, serial update, print e-records, ...), whether an electronic signature and an electronic record are needed. Each organization that has preferences has one organization row and one row per transaction type (45 in the test environment, VERIFIED). A new organization has none until they are loaded (VERIFIED).
This skill loads the preferences of YOUR OWN test inventory organization, with every signature and e-record switched OFF (the same values as the working organizations of the export). The organization is used by nobody, so nothing anyone else uses changes. Never load rows for another organization.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows added, existing rows unchanged) and the REST resource `electronicSignaturePreferences`. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |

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
2. **`<ORG>` has no electronic signature preferences yet.** Step 1 checks it, and the row helper in Step 2 stops if it has.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_EDR_ELECTRONIC_SIGN_PREF --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the first line (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name.
Expected package (VERIFIED): `ORA_EDR_SIGNATURE_ORGANIZATION.csv` (`OrganizationCode,IsSeedDataFlag`, one row per organization) and its child `ORA_EDR_SIGNATURE_TRANSACTION.csv` (`ORA_EDR_SIGNATURE_ORGANIZATION.OrganizationCode,TransactionTypeCode,SignatureEnabledFlag,SignatureMode,RecordEnabledFlag,SignatureModeEditableFlag,ObjectVersionNumber`, one row per organization and transaction type). The last line must say `matching rows for '<ORG>': 0`; otherwise stop (a load would update the existing preferences).

## Step 2: Build the rows
The helper copies the transaction types of a working organization of YOUR export and writes them for `<ORG>` with `SignatureEnabledFlag` N, `RecordEnabledFlag` N and `ObjectVersionNumber` 1:
```bash
python3 -I "<GF_SCRIPTS>/esign_rows.py" "<RUN>/export_before/"*.zip <ORG> "<RUN>/rows.json"
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip" --audit-from-metadata
```
Expected (VERIFIED): `template organization ...: wrote .../rows.json with 1 organization row and 45 transaction rows for <ORG>` (the number of transaction rows is the number of transaction types of the template organization), then `wrote .../load.zip | ORA_EDR_SIGNATURE_ORGANIZATION.csv: 1 row(s), ORA_EDR_SIGNATURE_TRANSACTION.csv: 45 row(s)  | other CSVs header only`.
Why `ObjectVersionNumber` 1: without it Oracle refuses the whole organization with `JBO-26040 ... ORA-01400: cannot insert NULL` (VERIFIED twice). `--audit-from-metadata` fills the who columns with the export's submitter, read at run time and never printed; the successful load used it (VERIFIED); whether it is needed on its own is a GUESS (the first try without both failed, the second with only it failed, the third with both passed).

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_EDR_ELECTRONIC_SIGN_PREF \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last line is `IMPORT RESULT: OK (0 failed objects)`, just after a line with `Status: Completed successfully`. If FSCR stopped waiting or the connection dropped after a ProcessId was printed, do NOT import again: wait 2 minutes, then fetch the result by ProcessId:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_EDR_ELECTRONIC_SIGN_PREF --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
Step 4's compare is the final proof either way. A refusal (`Completed with errors`, `IMPORT RESULT: NOT OK`) creates nothing: read the Oracle error lines printed above it, fix one thing, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`) and import again (at most 3 tries).
The log names two business objects, `Electronic Signature Organization` and `Electronic Signature Transaction` (`Total Objects Succeeded: 2`, VERIFIED); the transaction object says `This object was already processed`: that is normal.

## Step 4: Read back
Export again (the Step 1 export with `export_after` in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_EDR_ELECTRONIC_SIGN_PREF --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)`. `ORA_EDR_SIGNATURE_ORGANIZATION.csv` shows 1 added row and `ORA_EDR_SIGNATURE_TRANSACTION.csv` 45 added rows, all of `<ORG>` (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS.
Then read it by REST:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" electronicSignaturePreferences "q=OrganizationCode='<ORG>'" --fields OrganizationCode,OrganizationName
```
Want `count 1` with your `<ORG>` (VERIFIED).

## Rules and limits
- Only for your own test organization. Switching a signature ON for a real organization would ask its users for signatures; that is not covered by this skill.
- The rows go in as one organization with all its transaction rows (a child row is processed only with its parent in the same ZIP).
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1`: try 1 (ProcessId 100004744559718) and try 2 with `--audit-from-metadata` (100004743591527) refused with `ORA-01400: cannot insert NULL`, nothing created (export unchanged); try 3 with `ObjectVersionNumber` 1 (100004744557705) OK. Export compare: organizations 5 -> 6, transactions 225 -> 270, all added rows of `GAPFILL_AB_IN6_O1`, existing changed 0, PASS. REST `electronicSignaturePreferences`: count 1.
