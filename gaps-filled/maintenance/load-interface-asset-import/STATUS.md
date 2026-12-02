task_code: ORA_MNT_LOAD_INTERFACE_ASSET_IMPORT
task_name: Load Interface File for Asset Import
module: Maintenance
status: screen-only
filled_by: AB
date: 2026-12-02
minutes_to_write: 3
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: n/a (screen-only)
route: none (screen-only)
depends_on: none
test_records: none
notes: no FSM CSV and no usable REST route: catalog CSVExportImportSupportedFlag N and FSCR's task export refuses it (no ZIP, 2026-12-02); the same 8 asset-import REST names HTTP 404 (2026-12-02); the task runs Load Interface File for Import on an asset FBDI file, whose template, interface details number and job name are not in Oracle's public pages we could reach or in FSCR (checked 2026-12-02), so erpintegrations importBulkData cannot be called; assets are created by REST installedBaseAssets instead (gap skills import-assets and upload-asset-data, tested). Proof, 2026-12-02: (1) FSCR export_setup_task_csv.py --task-code ORA_MNT_LOAD_INTERFACE_ASSET_IMPORT --data printed 'CSVExportImportSupportedFlag is N ... no setup task CSV export was created' and wrote no ZIP; (2) REST GET of assetImportTemplates, assetImports, maintenanceAssetImports, assetInterfaces, assetUploads, installedBaseAssetImports, fbdiTemplates, assetImportBatches: each HTTP 404; (3) Oracle docs (Using Maintenance and FBDI for SCM index pages, 25D) did not name the asset import job, template or interface details; FSCR knowledge has only the catalog entry.
