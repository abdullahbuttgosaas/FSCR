# Manage Inventory Transaction Sources and Types (INV_MANAGE_INVENTORY_TRANSACTION_SOURCES_AND_TYPES): create a new record by FSM CSV

## What it is and when to use
A transaction source type says what a transaction is charged against (for example a donation program); a transaction type combines a source type with a transaction action (for example Issue from stores) and is what users pick on a miscellaneous transaction. This skill creates a NEW user-defined source type with one transaction type under it.

Use this skill to create a NEW user-defined transaction source type with one transaction type through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 80 characters in total |
| `<TODAY>` | today's date |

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
counts and ProcessIds. FSCR scripts print `StatusCode: (unknown)` even on success; that line is normal.

## Prerequisites
None. The record stands alone (VERIFIED: it loaded with no other record created first).

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code INV_MANAGE_INVENTORY_TRANSACTION_SOURCES_AND_TYPES --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `INV_INVENTORY_TRANSACTION_SOURCE_TYPE.csv`, `INV_INVENTORY_TRANSACTION_SOURCE_TYPE_TRANSLATION.csv`, `INV_INVENTORY_TRANSACTION_TYPE.csv` and `INV_INVENTORY_TRANSACTION_TYPE_TRANSLATION.csv` (user-defined source types and types).
Check that `<NAME>` is not in the export: `inspect_export.py "<zip>" --grep <NAME>` still prints each CSV's header
and total row count, but there must be no line starting with `row:` whose key column equals `<NAME>` exactly
(`--grep` matches part of a value, so an older record whose name merely starts the same way can show up; that one
does not block you). If the exact name exists, pick
another `<NAME>`; never reuse or update an existing record.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "INV_INVENTORY_TRANSACTION_SOURCE_TYPE.csv": [
    {
      "TransactionSourceTypeName": "<NAME>",
      "Description": "<NAME> test source"
    }
  ],
  "INV_INVENTORY_TRANSACTION_SOURCE_TYPE_TRANSLATION.csv": [
    {
      "INV_INVENTORY_TRANSACTION_SOURCE_TYPE.TransactionSourceTypeName": "<NAME>",
      "Language": "US",
      "SourceLang": "US",
      "TransactionSourceTypeName": "<NAME>"
    }
  ],
  "INV_INVENTORY_TRANSACTION_TYPE.csv": [
    {
      "INV_INVENTORY_TRANSACTION_SOURCE_TYPE.TransactionSourceTypeName": "<NAME>",
      "TransactionTypeName": "<NAME>",
      "TransactionActionId": "1",
      "TransactionSourceTypeName": "<NAME>",
      "TxnSourceTypeOVN": "1",
      "Description": "<NAME> test type"
    }
  ],
  "INV_INVENTORY_TRANSACTION_TYPE_TRANSLATION.csv": [
    {
      "INV_INVENTORY_TRANSACTION_SOURCE_TYPE.TransactionSourceTypeName": "<NAME>",
      "INV_INVENTORY_TRANSACTION_TYPE.TransactionTypeName": "<NAME>",
      "Language": "US",
      "SourceLang": "US",
      "TransactionTypeName": "<NAME>"
    }
  ]
}
```
The type row repeats the source type name in both `INV_INVENTORY_TRANSACTION_SOURCE_TYPE.TransactionSourceTypeName` and `TransactionSourceTypeName`; TxnSourceTypeOVN is `1` for a new source type (VERIFIED: copied from a working user-defined pair). TransactionActionId is Oracle's predefined action code: `1` = Issue from stores (VERIFIED: the REST resource inventoryTransactionTypes shows TransactionActionId 1 with TransactionAction 'Issue from stores'). To see the other action codes, read existing types live: `inventoryTransactionTypes?fields=TransactionActionId,TransactionAction&limit=200`. Leave StatusControlFlag and LocationRequiredFlag empty (GUESS: they default off). The type and the source type may have the same name (VERIFIED).

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code INV_MANAGE_INVENTORY_TRANSACTION_SOURCES_AND_TYPES --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
  --output-dir "<RUN_DIR>/import" --token-cache auto --no-open-browser
```
Note the ProcessId: the long number at the end of the written file names (for example 100004744433283). It is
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
   It must end with `RESULT: PASS` and list `<NAME>` among the added codes; existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. Read it back by REST as well (VERIFIED, resource exists):
   ```bash
   python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
     "/fscmRestApi/resources/11.13.18.05/inventoryTransactionTypes?q=TransactionTypeName='<NAME>'" --token-cache auto --no-open-browser \
     --output "<RUN_DIR>/rest_readback.json"
   ```
   `count` must be 1.

## Rules and limits
- TransactionSourceTypeName and TransactionTypeName must be unique (16-character names VERIFIED; maximum 80, GUESS from MTL_TRANSACTION_TYPES).
- Never send rows for predefined (system) source types or types; the export holds only user-defined ones.
- A REST resource exists: `inventoryTransactionTypes` (VERIFIED, GET by TransactionTypeName returns the new type).
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_TST1 (source type and type). Export before: 42 source types, 44 types. Import ProcessId 100004743513746: 0 failed objects. Export after: 43 and 45, existing changed 0. REST count 1.
