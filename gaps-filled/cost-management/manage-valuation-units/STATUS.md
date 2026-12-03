task_code: CST_MANAGE_VALUATION_UNITS
task_name: Manage Valuation Units
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 PASS on its 2nd try, missing rule; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: CST_MANAGE_VALUATION_STRUCTURES (own structure with no unit yet for the combination); cost organization with the signed-in account's Cost Accountant grant (AG COSTING)
test_records: GAPFILL_AB_CM5_VU1 (own test, 100004744525877); GAPFILL_AB_CM5_VU2F (fresh F v1.0.0, 100004744526849; first try refused 100004743560732); GAPFILL_AB_CM5_VU3R (R v1.0.1, 100004743562128; own structure GAPFILL_AB_CM5_VS3R 100004743561513)
notes: Cost Management batch 05 (sitting 3). No own retries. Safe because the unit is under an own structure that no real cost profile uses. A structure takes one unit per segment combination; with one inventory organization each new test needs a new own structure (all four AUTO/BOTH x ASSET/EXPENSE structures in set COMMON are now taken for this instance). Compares PASS (own: units 6 -> 7, details 6 -> 7; F: 7 -> 8; R: 8 -> 9; existing changed 0). no REST resource (costValuationUnits, valuationUnits HTTP 404). Minutes are batch shares.
