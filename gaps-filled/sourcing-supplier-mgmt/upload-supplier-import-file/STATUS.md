task_code: ORA_POZ_UPLOAD_SUPPLIER_IMPORT_FILE
task_name: Upload Supplier Import File
module: Sourcing and Supplier Management
status: tested
filled_by: AB
date: 2026-11-28
minutes_to_write: 6
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: yes (fresh F GAPFILL_AB_S5_SUP3F (load 4493859, supplier 12335) PASS on v1.0.0; wording fixed; re-test R GAPFILL_AB_S5_SUP5R (load 4493877, supplier 12338) PASS on v1.0.1, one wrong sentence (child log ids) fixed; re-test R2 GAPFILL_AB_S5_SUP7R (load 4493898, supplier 12340) PASS on v1.0.2, no wrong sentence)
route: FBDI zip PozSuppliersInt.csv by REST erpintegrations importBulkData (account prc$/supplier$/import$, InterfaceDetails=24, Import Suppliers NEW,N,<own batch id>) through rest_call.py; helper sourcing-supplier-mgmt/scripts/supplier_fbdi.py; no FSM CSV (task export refused, flag N)
depends_on: none
test_records: own GAPFILL_AB_S5_SUP1 (file UP1, batch BT1, load request 4493833, import request 4493836, supplier 12333); fresh GAPFILL_AB_S5_SUP3F (load 4493859, supplier 12335); re-tests GAPFILL_AB_S5_SUP5R (load 4493877, supplier 12338), GAPFILL_AB_S5_SUP7R (load 4493898, supplier 12340). All new PROSPECTIVE suppliers (CreationSourceCode IMPORT), each with its own batch id; suppliers cannot be deleted.
notes: Sourcing batch 05 (sitting 3). Level 'neither': task CSV export refused (flag N). uploadFileToUcm alone refused (HTTP 400, empty answer; 3 tries + 2 probes on the payables and supplier accounts, nothing created); importBulkData with the same file works. Proof of the upload: the Transfer File job returns the CSV, byte-identical to the sent one (UPLOAD CHECK). Safety: Import Suppliers only for the own batch id (probe request 4493830 on an empty own batch: Total record count 0; own run: Batch Id BT1, count 1, processed 1, rejected 0). The prefix finder DocumentIdsByFilePrefixRF finds no file after the load (stamped processed). Suggestions/fixes: a poll limit and ready wait loop and PAUSED state were missing in v1.0.0 (FIXED in v1.0.1: status --wait); child log ids were given as REQ+1/REQ+2 in v1.0.1 (WRONG, FIXED in v1.0.2: ids higher but not fixed); NOT applied (suggestions only): wrap calls in timeout 300; quote the build line; say the details lines 'Errors allowed' / 'ROWS parameter' are normal; say the Transfer File log prints no lines; add +1/+4 and +3/+4 to the seen child ids; a filled-in ready-to-paste block.
