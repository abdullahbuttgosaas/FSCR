task_code: ORA_RCS_MANAGE_SUPPLIER
task_name: Manage Intercompany and Contract Manufacturing Suppliers
module: Manufacturing
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 1
fresh_claude_pass: yes (F v1.0.0 PASS; R v1.0.1 PASS, no wrong sentence)
route: REST suppliers POST + child addresses POST (no FSM CSV: task export refused, CSVExportImportSupportedFlag N)
depends_on: none
test_records: GAPFILL_AB_MF1_SUP1 (own, PROSPECTIVE, number 12341, address GAPFILL_AB_MF1_A1); GAPFILL_AB_MF1_SUP2 (own, SPEND_AUTHORIZED, 12342, address A2); GAPFILL_AB_MF1_SUP3F (fresh F, 12343, address A3F); GAPFILL_AB_MF1_SUP4R (R, 12344, address A4R)
notes: Manufacturing batch 01 (sitting 1). Level neither: the CSV export is refused (flag N); REST suppliers creates the same record the task's pages make. Spend-authorized because only those can have sites (POZ-2130320 on a prospective supplier, VERIFIED). Site creation refused POZ-2130514 in two business units (the signed-in account is not a procurement agent there; making it one would grant a real user access, so not done); the site step stays GUESS. Suppliers cannot be deleted.
