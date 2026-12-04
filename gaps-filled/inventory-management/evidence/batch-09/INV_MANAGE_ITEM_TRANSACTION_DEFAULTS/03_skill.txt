# Manage Item Transaction Defaults (INV_MANAGE_ITEM_TRANSACTION_DEFAULTS): create a new record by FSM CSV

## What it is and when to use
Item transaction defaults give, per item and inventory organization, the default subinventory (and locator) for a transaction type such as receiving or shipping. This skill adds a default for YOUR OWN transactable test item, so no existing item changes.

Use this skill to create a NEW item transaction default (default subinventory) for your own item through the setup task's FSM CSV import (task-level export, then
task-level import of a package that holds only your new rows). It never changes an existing record.

Route: FSM CSV (task-level export and import, FSCR `shared/setup-export/task-level-export` and
`shared/setup-import/task-level-import`). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR repository (pack) root; run every command from there |
| `<GF_SCRIPTS>` | `gaps-filled/inventory-management/scripts` inside `<FSCR_ROOT>` |
| `<RUN_DIR>` | a run folder OUTSIDE the repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<ITEM>` / `<NAME>` | your own test item number: `<PREFIX>` plus a short upper-case suffix, max 30 characters in total (the setup row has no name of its own; your item marks it) |
| `<org code>` | an existing inventory organization code |

## Sign-in
Use FSCR's PKCE login (the person types their own Oracle user name and password in the browser; never type or
print them, and never print tokens or server addresses):
```bash
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If a valid sign-in is already cached (you were told so, or a read-only call works), skip this login and use
`--token-cache auto --no-open-browser` on every command. A sign-in lasts about an hour. On HTTP 401/403 or a call
that hangs, a new sign-in is needed: run the login above if you may, otherwise stop and report "SIGN-IN NEEDED".
On Windows set `PYTHONUTF8=1` first.

Privacy: FSCR starts every export and import file name with the environment name, and the process log names the
submitting user. The export and import scripts also print `Wrote <file path>` lines that contain the environment
name. Never paste file names, folder listings, script output or raw log text into a report; quote only codes,
counts and ProcessIds. FSCR scripts print `StatusCode: (unknown)` or `StatusCode: (no result yet)` even on success; those lines are normal. The
import also prints its ProcessId on screen as `Started setup task CSV import process: <ProcessId>`.

## Prerequisites
1. Choose an inventory organization and note its code as `<org code>`: list some with
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/inventoryOrganizations?limit=10&fields=OrganizationCode,MasterOrganizationCode&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/orgs.json"
```
and take one that has active storage subinventories (check with the subinventories command below; SubinventoryType 1 = Storage, 2 = Receiving; a DisableDate in the past means inactive, empty or future means active). If an earlier `<PREFIX>` test item exists, its organization is a good choice: `/fscmRestApi/resources/11.13.18.05/itemsV2?q=ItemNumber%20LIKE%20'<PREFIX>%25'&fields=ItemNumber,OrganizationCode&onlyData=true` (same command style as below; spaces in the URL written as %20) lists them. If the organization is its own item master (OrganizationCode equals MasterOrganizationCode), pick another one: the item steps below need a separate master.

**Order:** Step 1 (the read-only export) may and should be run BEFORE these prerequisites: do the Step 1 name check first, then create the item(s), then continue with Step 2.
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/subinventories?q=OrganizationCode='<org code>'&fields=SecondaryInventoryName,SubinventoryType,DisableDate&onlyData=true&limit=50" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/subinventories.json"
```
2. An item of your own, `<ITEM>` (`<PREFIX>` plus a short suffix), in the item master and assigned to your inventory organization, enabled for inventory transactions. Check first that the item does not exist yet (`count` 0):
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/itemsV2?q=ItemNumber='<ITEM>'&fields=ItemNumber,OrganizationCode&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/item_check.json"
```
Read the item master organization of your inventory organization (column MasterOrganizationCode):
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/inventoryOrganizations?q=OrganizationCode='<org code>'&fields=OrganizationCode,MasterOrganizationCode&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/org.json"
```
Create the item in the master organization, then assign it to your organization: write `<RUN_DIR>/item_master.json` with the body below (OrganizationCode = the master), POST it, then write `<RUN_DIR>/item_org.json` with the same body but OrganizationCode = your organization, and POST that too:
```json
{"OrganizationCode":"<master or your org code>","ItemNumber":"<ITEM>","ItemDescription":"<ITEM> test item","ItemClass":"Root Item Class","PrimaryUOMValue":"<UOM code, e.g. EA>","ItemStatusValue":"Active","LifecyclePhaseValue":"Production","InventoryItemFlag":true,"StockEnabledFlag":true,"MaterialTransactionEnabledFlag":true}
```
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py "/fscmRestApi/resources/11.13.18.05/itemsV2" \
  --method POST --body-file "<RUN_DIR>/item_master.json" --token-cache auto --no-open-browser --output "<RUN_DIR>/item_master_out.json"
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py "/fscmRestApi/resources/11.13.18.05/itemsV2" \
  --method POST --body-file "<RUN_DIR>/item_org.json" --token-cache auto --no-open-browser --output "<RUN_DIR>/item_org_out.json"
```
Each POST must answer HTTP 201 (VERIFIED with these values). PrimaryUOMValue takes the unit of measure CODE (VERIFIED: `EA` loaded; the name `Each` was refused with EGP-2776160). The second POST fails with EGP-2775153 if the item is not in the master yet. Run the check command again afterwards with `--output "<RUN_DIR>/item_check2.json"`: `count` 2 (master and your organization). If a POST answers HTTP 400 and the error text is unreadable, compare your body with the one above (field names and values); never POST the same item twice.
3. An existing active storage subinventory of that organization (only referenced): SubinventoryType 1 and no past DisableDate in the subinventories list above.

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code INV_MANAGE_ITEM_TRANSACTION_DEFAULTS --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `INV_ITEM_LOCATOR_DEFAULT.csv` (one row per organization, item, default type and, when used, locator: columns Location and StructureInstanceCode, which this skill leaves empty).
Check that `<NAME>` is not in the export: `inspect_export.py "<zip>" --grep <NAME>` still prints each CSV's header
and total row count, plus a final `matching rows for '<NAME>': N` line; there must be no (indented) `row:` line whose key column equals `<NAME>` exactly
(`--grep` matches part of a value, so an older record whose name merely starts the same way can show up; that one
does not block you). If the exact name exists, pick
another `<NAME>`; never reuse or update an existing record.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "INV_ITEM_LOCATOR_DEFAULT.csv": [
    {
      "SubinventoryCode": "<active STORAGE subinventory of that organization>",
      "DefaultType": "2",
      "OrganizationCode": "<inventory organization code>",
      "ItemNumber": "<ITEM>"
    }
  ]
}
```
`<NAME>` for this task is your item number `<ITEM>`. Name the item `<ITEM>`: `<PREFIX>` plus a short suffix (for example ITM1); your record is found by it. DefaultType 2 is one of the types in the existing rows (VERIFIED loaded; the existing rows also use 1 and 4; meaning of each value GUESS: 1 shipping, 2 receiving).

The subinventory must be active and of type Storage (VERIFIED: a disabled one was refused with INV_INSTP_ACTIV_STRG_SUB). Pick one from the subinventories list of the prerequisites with SubinventoryType 1 and no past DisableDate.
The item must be enabled for transactions (VERIFIED: an item without MaterialTransactionEnabledFlag was refused with INV_MATRX_ITEM_NOTTRANSACTABLE); the item body in the prerequisites sets it.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code INV_MANAGE_ITEM_TRANSACTION_DEFAULTS --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
  --output-dir "<RUN_DIR>/import" --token-cache auto --no-open-browser
```
Note the ProcessId: the 15-digit number in the written file names, just before `.json` or `_process_log.txt` (for example 100004744433283). It is
the key to the full process log. The "Request ID" inside the log is a different number (the ESS request).
Check the log with the helper; do not print the raw log (it is one line with literal `\r\n` and names the
environment and the submitter):
```bash
python3 <GF_SCRIPTS>/check_import_log.py "<RUN_DIR>/import/<the only *_process_log.txt file in that folder>"
```
It must end with `IMPORT RESULT: OK (0 failed objects)`. Look at the business object line too: an insert error
shows there as `Completed with errors` with a JBO message even when the row count says `0 rows of them failed`.
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4.

## Step 4: Read back
1. Export again into `<RUN_DIR>/export_after` (same command as Step 1, other folder).
2. Compare:
   ```bash
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before "<RUN_DIR>/export_before/<zip>" \
     --after "<RUN_DIR>/export_after/<zip>" --prefix <PREFIX>
   ```
   It must end with `RESULT: PASS`, and `<NAME>` must appear in the bracketed list after `<PREFIX> rows added N` on the
   line of each CSV you sent rows for (N is the number of your rows in that CSV; the list also shows any prefix names
   your rows only refer to, so it can be longer than N); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- One default per organization, item, default type (and locator): your item must have none yet (Step 1 name check).
- Use only your own items; never add rows for other people's items.
- No REST resource is used for this setup row; the export compare is the proof (the item itself is read by REST itemsV2).
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Try 1 with item FSCRT_HF_GF_ITM1 (not transaction-enabled) refused (INV_MATRX_ITEM_NOTTRANSACTABLE, ProcessId 100004743573259). Try 2 with transactable item FSCRT_HF_GF_ITM2 and a disabled subinventory refused (INV_INSTP_ACTIV_STRG_SUB, ProcessId 100004743571877). Exports confirmed nothing created. Try 3 with item FSCRT_HF_GF_ITM2 and an active storage subinventory: ProcessId 100004743574233, 0 failed objects. Export before: 13 defaults. Export after: 14, existing changed 0.
