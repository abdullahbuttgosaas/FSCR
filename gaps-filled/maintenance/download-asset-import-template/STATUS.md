task_code: ORA_MNT_DOWNLOAD_ASSET_IMPORT_TEMPLATE
task_name: Download Asset Import Template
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
notes: no FSM CSV and no REST route: catalog CSVExportImportSupportedFlag N and FSCR's task export refuses it (no ZIP, 2026-12-02); 8 REST names tried for asset import or templates (assetImportTemplates, assetImports, maintenanceAssetImports, assetInterfaces, assetUploads, installedBaseAssetImports, fbdiTemplates, assetImportBatches) all HTTP 404 (2026-12-02); the task only downloads Oracle's file-based import template (from the task page or Oracle's FBDI guide), which creates no setup data. Proof, 2026-12-02: (1) FSCR export_setup_task_csv.py --task-code ORA_MNT_DOWNLOAD_ASSET_IMPORT_TEMPLATE --data printed 'CSVExportImportSupportedFlag is N ... no setup task CSV export was created' and wrote no ZIP; (2) REST GET of assetImportTemplates, assetImports, maintenanceAssetImports, assetInterfaces, assetUploads, installedBaseAssetImports, fbdiTemplates, assetImportBatches: each HTTP 404; (3) Oracle docs (Using Maintenance and FBDI for SCM index pages, 25D) did not name the asset import job, template or interface details; FSCR knowledge has only the catalog entry.
