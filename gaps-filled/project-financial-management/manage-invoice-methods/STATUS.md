task_code: PJB_MANAGE_INVOICE_METHODS
task_name: Manage Invoice Methods
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 2
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.1, no wrong sentence)
route: FSM CSV (ORA_PJB_BILLING_METHOD + ASSIGNMENTS + TRANSLATION), round-trip copy of an active invoice method with IntercompanyMethod=N; read-back by second export
depends_on: a working invoice method to copy
test_records: FSCRT_AA_GF_IM1 (100004744539985, own test); FSCRT_AA_GF_IMF (100004744540903, fresh F)
notes: PFM batch 14 (sitting 7, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); IntercompanyMethod N, BillMethodFlag I. Written after the template fix (v1.0.1); first fresh test PASS, no wrong sentence. Own read-back of all records in a new export at the end of the sitting: all present.
