task_code: ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES
task_name: Manage Receivables Document Sequences
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 12
minutes_to_test: 6
waiting_minutes: 10
fresh_claude_pass: yes (F passed; a missing command was added, R passed; notes only after R)
route: FSM CSV task import (FND_APP_DOCSEQ.csv, no assignment); read back by REST documentSequences and export compare
depends_on: none for a sequence with no assignment (an assignment needs a Receivables document sequence category)
test_records: sequences GAPFILL_AB_AR11_DS1, GAPFILL_AB_AR11_DS2F, GAPFILL_AB_AR11_DS3R (type A, no assignment)
notes: Export was empty (0 Receivables sequences): ApplicationId 222, TableName RA_CUSTOMER_TRX_ALL and the Receivables profile option module id were accepted. REST documentSequences refuses TableName in fields. ProcessIds 100004744564262 (own), 100004743595323 (F), 100004744565229 (R).
