# Associate Fixed Asset Books with Inventory Organizations (ORA_RCS_ASSOCIATE_FABOOK_WITH_INVENTORY_ORGANIZATION): link a corporate asset book to an own inventory organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 15 (sitting 8, AB), 2026-12-07. Version 1.0.0.
**Status: written, not tested (unsafe to test on the tested environment: uses up a permanent slot).** That environment has no fixed asset book; a book needs Fixed Assets System Controls, a one-time setting per environment that cannot be removed. The steps below are complete; Step 3 was proved only for the refused case (no book).

## What it is and when to use
An inventory organization can name the Fixed Assets corporate book that receives assets created from its inventory (for example capitalized items). The task's CSV `ORA_RCS_FIXED_ASSET_CORPORATE_BOOK_FOR_INVENTORY_ORGANIZATION.csv` has two columns, `OrganizationCode` and `FABookTypeCode` (VERIFIED). One row links one organization to one book (GUESS: one corporate book per organization, from the column layout).
Use it only for YOUR OWN test organization, and only in an environment where a corporate asset book already exists.
Route: FSM CSV (VERIFIED: export works; the import reaches the row and validates the book).

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` |
| `<ORG>` | YOUR OWN test inventory organization, containing `<PREFIX>` |
| `<BOOK>` | the code of an existing CORPORATE asset book (Prerequisite 2) |

On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, write paths as `E:/...` and use `python` for `python3`.

## Sign-in
`cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto` (a person completes the browser page; skip if a sign-in is cached). Never print user names, tokens or server addresses.

## Prerequisites
1. Your own test organization `<ORG>` (check it, and create it if needed, with Prerequisite 1 of `../subinventories-and-locators/SKILL.md`):
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode,ManagementBusinessUnitName
```
2. **A corporate fixed asset book** whose ledger matches `<ORG>`'s business unit (GUESS from Oracle's Fixed Assets setup: the book is tied to a primary ledger). No REST resource for books was found (`assetBooks`, `assetBooksLOV`, `fixedAssetBooks`, `bookControls`: HTTP 404, VERIFIED 2026-12-07). Find the books with a read-only export of the Fixed Assets task that lists them (task `FA_MANAGE_ASSET_BOOKS`, GUESS of the code: check the setup task catalog `knowledge/setup-task-catalog/release/setupTasksAll.json` for "Manage Asset Books") and take a book of class CORPORATE.
   **If there is no book, stop here.** Creating a book needs Fixed Assets System Controls (a one-time setting per environment that cannot be deleted, and the asset key flexfields), so it uses up a permanent slot: do not create it in a shared test environment without the owner's written OK.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_FABOOK_WITH_INVENTORY_ORGANIZATION --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>
```
Expected (VERIFIED): one file `ORA_RCS_FIXED_ASSET_CORPORATE_BOOK_FOR_INVENTORY_ORGANIZATION.csv` (columns `OrganizationCode`, `FABookTypeCode`; 0 rows on the tested environment). No `row:` line may show `<ORG>` (if one does, `<ORG>` already has a book: a load would change it; stop).

## Step 2: Build the row
`<RUN>/rows.json`:
```json
{"ORA_RCS_FIXED_ASSET_CORPORATE_BOOK_FOR_INVENTORY_ORGANIZATION.csv": [{"OrganizationCode": "<ORG>", "FABookTypeCode": "<BOOK>"}]}
```
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "$(ls "<RUN>/export_before/"*.zip)" --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"
```
Expected: `wrote ... | ORA_RCS_FIXED_ASSET_CORPORATE_BOOK_FOR_INVENTORY_ORGANIZATION.csv: 1 row(s)  | other CSVs header only` (VERIFIED).

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_RCS_ASSOCIATE_FABOOK_WITH_INVENTORY_ORGANIZATION \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
Keep the ProcessId. Success would be `A total of 1 rows were processed. 0 rows of them failed` and `IMPORT RESULT: OK (0 failed objects)` (GUESS: not seen, no book). With a book that does not exist (VERIFIED): `Row Identifier: <ORG>. Status: Error. Message Code: FND_CMN_INVALID_ATTRB_API_SERV. Message Text: The value of the attribute Fixed Asset Corporate Book isn't valid.`; nothing is created.

## Step 4: Read back
Export again (the Step 1 export with `export_after` in place of `export_before`) and compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want your `<ORG>` row added and `RESULT: PASS (only prefix rows added, existing changed 0)` (GUESS for the success case; VERIFIED for the refused case: 0 -> 0, PASS with nothing added).

## Rules and limits
- Only your own organization; a book on a real organization changes where its assets go.
- Never create Fixed Assets System Controls or a book only to test this task in a shared environment (permanent).
- New records only; never edit or delete an existing record. Never import the full export.
- Never print or save sign-in values, tokens, server addresses or user names.

## Proof try (VERIFIED, 2026-12-07; do not reuse the codes)
`GAPFILL_AB_IN6_O1` with book `GAPFILL_AB_NOBOOK` (does not exist): refused, `The value of the attribute Fixed Asset Corporate Book isn't valid.` (ProcessId 100004743590720); after-export unchanged (0 -> 0, PASS). What would make it safe: an environment that already has a corporate asset book (then Steps 1-4 as written, on an own organization), or the environment owner's written OK to set up System Controls and a book.
