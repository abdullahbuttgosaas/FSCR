task_code: CE_MANAGE_CASH_MANAGEMENT_LOOKUPS
task_name: Manage Cash Management Lookups
module: Cash Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FUN_APP_GENERIC_LOOKUP set); read-back REST standardLookups (type and lookupCodes)
depends_on: none (new disabled code on an existing extensible type)
test_records: GAPFILL_AB_C2_LK1 on CE_INTERNAL_BALANCE_CODES, disabled (100004744458797, own test); GAPFILL_AB_C2_LK2F, disabled (100004743505825, fresh F (v1.0.0))
notes: Cash Management batch 02 (sitting 1). Own test PASS first try (codes 10 -> 11, READBACK PASS, EnabledFlag N). Export lists only the task's own added codes (0 rows before), so REST is the read-back. Only CE_INTERNAL_BALANCE_CODES is extensible (level E). F PASS (11 -> 12), no wrong sentence; I checked the code list myself (both codes N). Suggestions NOT applied: say earlier test codes show in the export; check package content before import.
