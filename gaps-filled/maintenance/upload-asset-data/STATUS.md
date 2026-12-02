task_code: ORA_MNT_UPLOAD_ASSET_DATA
task_name: Upload Asset Data
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 5
minutes_to_test: 2
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 passed, no wrong sentence)
route: REST installedBaseAssets POST per CSV row with helper asset_upload.py (GET first, POST once, GET after); no FSM CSV (flag N, export refused)
depends_on: an existing maintenance-enabled organization and the unit Each (read live); body proven in ORA_MNT_IMPORT_ASSETS
test_records: GAPFILL_AB_M1_AS2, GAPFILL_AB_M1_AS3 (own test); GAPFILL_AB_M1_AS5F, GAPFILL_AB_M1_AS6F (fresh F v1.0.0); all item-less, not maintainable, no work orders
notes: Maintenance batch 03 (sitting 1). Own test and fresh F: every row CREATED, read back count 1, RESULT: PASS. REST has no ProcessId: proof is GET before and after per row. Minutes are shares.
