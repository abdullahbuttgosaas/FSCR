task_code: PJF_MANAGE_PREDEFINED_SOURCES_AND_DOCUMENTS
task_name: Manage Project Transaction Sources
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 12
waiting_minutes: 7
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.2)
route: FSM CSV (PJF_TXN_SOURCE + PJF_TXN_DOC + PJF_TXN_DOC_ENTRY + 3 translations), round-trip copy of the predefined source Oracle Fusion Payroll with all its documents under a new third-party source (PredefinedFlag N, AcctSourceCode PA); read-back by second export
depends_on: none (a predefined source to copy)
test_records: FSCRT_AA_GF_PS1 (100004744568235, own test); FSCRT_AA_GF_PSF (100004744569039, fresh F (v1.0.0)); FSCRT_AA_GF_PSR (100004743598524, fresh R (v1.0.1)); FSCRT_AA_GF_PS2R (100004744568576, fresh R (v1.0.2))
notes: PFM batch 17 (sitting 9, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); 2 documents, 2 entries, PredefinedFlag N, AcctSourceCode PA. Fresh F PASS; tester reported: Prerequisite 1 implied every predefined document carries a non-PA AcctSourceCode (the Payroll documents already carry PA); Step 4 did not explain that the document 'rows processed' line counts 1 for 2 documents; fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
