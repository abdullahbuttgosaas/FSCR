task_code: PJB_MANAGE_INVOICE_FORMATS_FOR_INTERPROJECT_BILLING
task_name: Manage Invoice Formats: Interproject Billing Formats
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 2
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.1)
route: FSM CSV (PJB_INVOICE_FORMAT + PJB_INVOICE_FORMAT_DETAIL), rows written in full; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_IPF1 (100004743602688, own test); FSCRT_AA_GF_IPF2F (100004744580949, fresh F (v1.0.0)); FSCRT_AA_GF_IPF2R (100004743615505, fresh R (v1.0.1))
notes: PFM batch 22 (sitting 11, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); type LABOR, grouping Expenditure Type, one detail line (positions 1 to 30). The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS; tester reported: 'compare_exports.py prints whole rows on its added: lines' is only half true (a file compared with --key shows the key; only a file without a key shows the whole row); the Prerequisites said a refused row creates nothing 'VERIFIED' while Step 4 said 'VERIFIED in other tasks' (this task had no refused try); fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
