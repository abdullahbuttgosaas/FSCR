task_code: PJB_MANAGE_INVOICE_FORMATS
task_name: Manage Invoice Formats
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 4
minutes_to_test: 11
waiting_minutes: 8
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.1)
route: FSM CSV (PJB_INVOICE_FORMAT + PJB_INVOICE_FORMAT_DETAIL), rows written in full; read-back by second export
depends_on: none
test_records: FSCRT_AA_GF_IF1 (100004744569895, refused PJB_INV_FMT_GRP_MND: grouping option missing, nothing created); FSCRT_AA_GF_IF2 (100004743603550, refused: valid detail record required, nothing created); FSCRT_AA_GF_IF3 (100004743604121, own test); FSCRT_AA_GF_IFF (100004743604198) (stopped tester, not counted); FSCRT_AA_GF_IF4F (100004744582144, fresh F (v1.0.0)); FSCRT_AA_GF_IF4R (100004744582398, fresh R (v1.0.1))
notes: PFM batch 22 (sitting 11, AA). Earlier tries refused (see test_records); each cause proven by the Oracle message, fixed one thing at a time. Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); type LABOR, grouping Expenditure Type, one detail line (positions 1 to 30). The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS; tester reported: Step 4 said a refused row creates nothing 'VERIFIED in other tasks of this module', while this task's own tries 1 and 2 proved it (the Prerequisites line said VERIFIED); the worked example's ProcessIds looked out of order with no explanation; fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
