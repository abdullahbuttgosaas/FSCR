task_code: ORA_RCS_ASSOCIATE_FABOOK_WITH_INVENTORY_ORGANIZATION
task_name: Associate Fixed Asset Books with Inventory Organizations
module: Inventory Management
status: written
filled_by: AB
date: 2026-12-07
minutes_to_write: 5
minutes_to_test: 0
waiting_minutes: 4
fresh_claude_pass: not run (written, unsafe to test)
route: FSM CSV ORA_RCS_FIXED_ASSET_CORPORATE_BOOK_FOR_INVENTORY_ORGANIZATION.csv (task export + import), export compare read-back; no REST resource for books (assetBooks, assetBooksLOV, fixedAssetBooks, bookControls: HTTP 404)
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (an own test organization); an existing corporate fixed asset book (needs FA System Controls, ledger, calendars)
test_records: none created (proof try GAPFILL_AB_IN6_O1 + book GAPFILL_AB_NOBOOK refused)
notes: Inventory Management batch 15 (sitting 8, AB). unsafe to test: uses up a permanent slot. The environment has no fixed asset book (export 0 rows; Fixed Assets notes 2026-12-02: no System Controls, no books), and a book needs Fixed Assets System Controls, a one-time setting per environment that cannot be removed. Proof try ProcessId 100004743590720 refused: FND_CMN_INVALID_ATTRB_API_SERV "The value of the attribute Fixed Asset Corporate Book isn't valid."; after-export unchanged (0 -> 0, PASS): nothing created. What would make it safe: an environment that already has a corporate asset book (then run the skill on an own organization), or the environment owner's written OK to set up System Controls and a book.
