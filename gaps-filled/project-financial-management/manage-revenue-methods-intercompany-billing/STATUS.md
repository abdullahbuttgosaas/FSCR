task_code: PJB_MANAGE_INTERCOMPANY_BILLING_INDICATOR_ON_REVENUE_METHODS
task_name: Manage Revenue Methods: Intercompany Billing Indicator
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (first fresh test F on v1.0.1 PASS, no wrong sentence)
route: FSM CSV (ORA_PJB_BILLING_METHOD + ASSIGNMENTS + TRANSLATION), round-trip copy of a working revenue method with IntercompanyMethod=Y; read-back by second export
depends_on: a working revenue method to copy
test_records: FSCRT_AA_GF_RMI1 (100004744523190, own test); FSCRT_AA_GF_RMIF (100004744524403, fresh F (v1.0.1))
notes: PFM batch 11 (sitting 6, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); row_check: IntercompanyMethod Y, BillMethodFlag R. First fresh test on v1.0.1 (it waited for the task that shares its package/scope): PASS, no wrong sentence. Own read-back of all records in a new export: all present.
