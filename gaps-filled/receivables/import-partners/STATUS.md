task_code: HZ_IMPORT_PARTNERS
task_name: Import Person and Organization
module: Receivables
status: written
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 0
waiting_minutes: 4
fresh_claude_pass: n/a (not tested)
route: REST crmRestApi importActivities (read verified); file reference step open
depends_on: a way to get the content id of an uploaded file (open)
test_records: none (nothing posted)
notes: Catalog CSV flag N (export makes no package). importActivities needs DataFiles.InputFileContentId of a file already in the content server; the same step failed 3 times in gap skill common-features/load-geography-interface-data (inline 400; UCMFA0+DocumentId read another document; numeric id ERROR), and the erpintegrations ucmDocumentLookup finder is invalid (400) here. A 4th try of the same step adds nothing. Tested alternative for one party: gap skill create-customer.
