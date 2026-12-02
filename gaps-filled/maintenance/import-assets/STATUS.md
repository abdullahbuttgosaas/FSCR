task_code: ORA_MNT_IMPORT_ASSETS
task_name: Import Assets
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 8
minutes_to_test: 2
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 and R v1.0.1 passed; R reported no wrong sentence)
route: REST installedBaseAssets POST (no FSM CSV: flag N, export refused; FBDI job and template not found)
depends_on: an existing maintenance-enabled organization and the unit Each (both read live by REST)
test_records: GAPFILL_AB_M1_AS1 (own test, try 6 after 5 refused tries, nothing created by them); GAPFILL_AB_M1_AS4F (fresh F v1.0.0); GAPFILL_AB_M1_AS7R (R v1.0.1); all item-less, not maintainable, no work orders
notes: Maintenance batch 03 (sitting 1). REST has no ProcessId: proof is GET count 0 before and count 1 after. Own test refusals (each HTTP 400, nothing created): ItemId required; CurrentLocationContext required; Quantity required; AssetTrackingCode not valid (ItemId 0 without ItemRequiredFlag false); fixed by comparing with a working item-less asset (ItemRequiredFlag false, Quantity 1, UOM Each, location ORA_UNKNOWN, NewWoAllowedFlag false). Minutes are shares.
