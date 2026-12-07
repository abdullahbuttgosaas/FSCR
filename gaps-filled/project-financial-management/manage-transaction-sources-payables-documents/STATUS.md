task_code: PJF_MANAGE_PAYABLES_SOURCE_DOCUMENTS
task_name: Manage Project Transaction Sources: Payables Documents
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 12
waiting_minutes: 8
fresh_claude_pass: yes (fresh F PASS on v1.0.1; wrong sentence fixed, fresh R PASS on v1.0.2)
route: FSM CSV (PJF_TXN_SOURCE + PJF_TXN_DOC + PJF_TXN_DOC_ENTRY + 3 translations), round-trip copy of the predefined source Oracle Fusion Payables with all its documents under a new third-party source (PredefinedFlag N, AcctSourceCode PA); read-back by second export
depends_on: none (a predefined source to copy)
test_records: FSCRT_AA_GF_PD1 (100004744567891, try 1 with the documents' own AcctSourceCode AP_INV: PJF_SETUP_PJC_DOC_ACCT_SRC_ERR, nothing created); FSCRT_AA_GF_PD2 (100004744566813, own test); FSCRT_AA_GF_PDF (100004743599351, fresh F (v1.0.1)); FSCRT_AA_GF_PDR (100004744568541, fresh R (v1.0.2))
notes: PFM batch 17 (sitting 9, AA). Earlier tries refused (see test_records); each cause proven by the Oracle message, fixed one thing at a time. Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); 6 documents, 30 entries, PredefinedFlag N, AcctSourceCode PA. Fresh F PASS; tester reported: Prerequisite 1 said the Payables documents carry AP_INV; the Payment document carries AP_PAY; fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
