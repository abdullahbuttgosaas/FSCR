task_code: CST_MANAGE_VALUATION_STRUCTURES
task_name: Manage Valuation Structures
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 5
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: none (attribute combination must be new in the set)
test_records: GAPFILL_AB_CM2_VS1 (COMMON, BOTH, EXPENSE, COST_ORG_INV_ORG, VALU) (own test, 100004744521707); GAPFILL_AB_CM2_VS2F (COMMON, AUTO, EXPENSE, COST_ORG_INV_ORG, VALU) (fresh F v1.0.0, 100004744521725)
notes: Cost Management batch 02 (sitting 1). own try 1 (type ASSET, ProcessId 100004744525175) refused CST_VSTRC_DUPLICATE_STRUCT_E (same attributes as an existing structure; nothing created), try 2 with type EXPENSE passed; fresh import poll ended in a read timeout (no log saved); log fetched later by ProcessId: Completed successfully, 0 failed. Compares PASS (own: structures 8 -> 9; fresh: 9 -> 10; existing changed 0). no REST resource (valuationStructures HTTP 404). Minutes are batch shares.
