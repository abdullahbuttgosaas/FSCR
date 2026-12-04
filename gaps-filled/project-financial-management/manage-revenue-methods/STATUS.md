task_code: PJB_MANAGE_REVENUE_METHODS
task_name: Manage Revenue Methods
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-04
minutes_to_write: 2
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ORA_PJB_BILLING_METHOD + ASSIGNMENTS + TRANSLATION), round-trip copy of an active revenue method with IntercompanyMethod=N; read-back by second export
depends_on: a working revenue method to copy
test_records: FSCRT_AA_GF_RM1 (100004743567933, own test); FSCRT_AA_GF_RMF (100004743572080, fresh F (v1.0.0))
notes: PFM batch 15 (sitting 8, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); IntercompanyMethod N, BillMethodFlag R. Fresh F PASS, no wrong sentence; tester suggestions only (in CHANGELOG). Own read-back of all records in a new export at the end of the sitting: all present.
