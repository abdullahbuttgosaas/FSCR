task_code: ORA_POZ_LOAD_SUPPLIER_INTERFACE_VIA_SCHEDULED_PROCESS
task_name: Load Supplier Interface through Scheduled Process
module: Sourcing and Supplier Management
status: tested
filled_by: AB
date: 2026-11-28
minutes_to_write: 6
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: yes (fresh F GAPFILL_AB_S5_SUP4F (load 4493858, supplier 12336) PASS on v1.0.0; wording fixed; re-test R GAPFILL_AB_S5_SUP6R (load 4493876, supplier 12337) PASS on v1.0.1, one wrong sentence (child log ids) fixed; re-test R2 GAPFILL_AB_S5_SUP8R (load 4493897, supplier 12339) PASS on v1.0.2, no wrong sentence)
route: FBDI zip PozSuppliersInt.csv by REST erpintegrations importBulkData (account prc$/supplier$/import$, InterfaceDetails=24, Import Suppliers NEW,N,<own batch id>) through rest_call.py; helper sourcing-supplier-mgmt/scripts/supplier_fbdi.py; no FSM CSV (task export refused, flag N)
depends_on: ORA_POZ_UPLOAD_SUPPLIER_IMPORT_FILE (the same importBulkData call uploads the file)
test_records: own GAPFILL_AB_S5_SUP2 (file LD2, batch BT2, load request 4493847, supplier 12334); fresh GAPFILL_AB_S5_SUP4F (load 4493858, supplier 12336); re-tests GAPFILL_AB_S5_SUP6R (load 4493876, supplier 12337), GAPFILL_AB_S5_SUP8R (load 4493897, supplier 12339). All new PROSPECTIVE suppliers (CreationSourceCode IMPORT), each with its own batch id; suppliers cannot be deleted.
notes: Sourcing batch 05 (sitting 3). Level 'neither': task CSV export refused (flag N). Load Interface File for Import (import process 24) puts 1 row in POZ_SUPPLIERS_INT ('1 Row successfully loaded', child log), then Import Suppliers (/oracle/apps/ess/prc/poz/supplierImport, ImportSuppliers, NEW,N,<batch>) creates the supplier; the batch id keeps other people's interface rows out. Read back by REST suppliers. Suggestions/fixes: a poll limit and ready wait loop and PAUSED state were missing in v1.0.0 (FIXED in v1.0.1: status --wait); child log ids were given as REQ+1/REQ+2 in v1.0.1 (WRONG, FIXED in v1.0.2: ids higher but not fixed); NOT applied (suggestions only): wrap calls in timeout 300; quote the build line; say the details lines 'Errors allowed' / 'ROWS parameter' are normal; say the Transfer File log prints no lines; add +1/+4 and +3/+4 to the seen child ids; a filled-in ready-to-paste block.
