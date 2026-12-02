task_code: ORA_CML_SET_UP_CHARGE_NAMES
task_name: Manage Charge Names
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare + REST
depends_on: none
test_records: GAPFILL_AB_CM1_CH1 (own test, 100004744519937); GAPFILL_AB_CM1_CH2F (fresh F v1.0.0, 100004744524908)
notes: Cost Management batch 01 (sitting 1). Own test PASS first try (own: charges 8 -> 9; fresh: 9 -> 10; existing changed 0). REST landedCostCharges count 1 (own and fresh), Common Set, IsUsed N. Fresh F PASS. Tester said only 3 seeded ORA_ charges: not wrong (the export has 4, ORA_DISCOUNT too; inspect_export shows 3 sample rows); suggestions not applied: say how to see <SET> (--grep ORA_ or --rows), REST shows TrackMissingInvoicesFlag as False. Minutes are batch shares.
