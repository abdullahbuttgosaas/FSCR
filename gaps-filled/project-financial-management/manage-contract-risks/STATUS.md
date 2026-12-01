task_code: OKC_MANAGE_CONTRACTS_RISKS
task_name: Manage Contract Risks
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (OKC_RISK_EVENT); read-back = export compare (REST names tried: HTTP 404)
depends_on: none (stand-alone record)
test_records: GAPFILL_AB_PF3_RK1 (100004744483748, own test); GAPFILL_AB_PF3_RK2F (100004744482592, fresh F (v1.0.0))
notes: PFM batch 03 (sitting 2). New stand-alone record in OKC_RISK_EVENT. Own test PASS on try 1 (start date sent): 1 row processed, 0 failed; export compare 0 -> 1 rows, added only the new record, removed 0, changed 0: RESULT PASS. No REST resource found. Fresh tester notes (suggestions only, NOT applied): the row-count line lists only CSV files (XML not counted); give a command to check NAME is not in the export; say plainly that later runs see earlier test rows; a variable block at the top.
