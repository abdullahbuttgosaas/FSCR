task_code: PJF_MANAGE_INVENTORY_SOURCE_DOCUMENTS
task_name: Manage Project Transaction Sources: Inventory Documents
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 2
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.2, no wrong sentence)
route: FSM CSV (PJF_TXN_SOURCE + PJF_TXN_DOC + PJF_TXN_DOC_ENTRY + 3 translations), round-trip copy of the predefined source Oracle Fusion Cost Management, document Miscellaneous Inventory only under a new third-party source (PredefinedFlag N, AcctSourceCode PA); read-back by second export
depends_on: none (a predefined source to copy)
test_records: FSCRT_AA_GF_ID1 (100004743598382, own test); FSCRT_AA_GF_IDF (100004743599479, fresh F (v1.0.2))
notes: PFM batch 18 (sitting 9, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); 1 document, 2 entries, PredefinedFlag N, AcctSourceCode PA. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
