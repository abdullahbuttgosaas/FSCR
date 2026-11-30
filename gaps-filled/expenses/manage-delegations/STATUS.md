task_code: ORA_EXM_MANAGE_DELEGATIONS
task_name: Manage Delegations
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 10
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (ORA_EXM_DELEGATIONS) + REST hcmRestApi publicWorkers (expand=assignments) to build the row; helper expenses/scripts/delegation_row.py
depends_on: two own GAPFILL test workers with an assignment and a work e-mail (made earlier by the GoSaaS gap fill)
test_records: GAPFILL_AB_E4_DL1 (own test worker to own test worker) (100004743493489, own test); GAPFILL_AB_E4_DL2F (100004743492783, fresh F (v1.0.0)); GAPFILL_AB_E4_DL3R (100004744454980, re-test R (v1.0.1))
notes: Expenses batch 04 (sitting 2). Own try 1 (ProcessId 100004743492723: delegate display name, wrong assignment name) Completed with warnings, 0 rows, nothing created. Try 2 PASS: DelegateName = delegate ListName, AssignmentName = owner's assignment name, AssignmentEmail = owner's work e-mail; 1 row processed, 0 failed; export compare PASS (2 -> 3). The export shows the owner's ListName in AssignmentName. Round F (v1.0.0) PASS but reported wrong/unclear sentences: no duplicate check before import and a loose read-back (any new row). Fixed in v1.0.1 (delegation_row.py --check-export prints MATCHING ROWS before and after); round R (v1.0.1): PASS (MATCHING ROWS 0 -> 1, rows 4 -> 5), no wrong sentence. Suggestions NOT applied: use other example worker numbers in Placeholders; reword 'more after tests'; the ROW WRITTEN line shows only the value shape.
