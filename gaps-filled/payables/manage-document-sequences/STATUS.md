task_code: AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES
task_name: Manage Payables Document Sequences
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 8
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F passed; missing <APPLICATION_ID> placeholder fixed; retest R passed with no wrong sentence)
route: FSM setup CSV import, FND_APP_DOCSEQ.csv; REST genericLookups (ModuleId) + documentSequences (read-back)
depends_on: Payables ModuleId read live by REST genericLookups (any AP lookup type)
test_records: FSCRT_AK_GF_DS1; FSCRT_AK_GF_DS1F; FSCRT_AK_GF_DS1R
notes: sequence header only; ModuleId required and read live by REST genericLookups; the assignment to a category/ledger is described (GUESS) but not loaded because it would change everyone's voucher numbering
