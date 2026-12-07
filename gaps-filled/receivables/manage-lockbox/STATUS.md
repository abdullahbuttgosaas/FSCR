task_code: AR_MANAGE_LOCKBOX
task_name: Manage Lockbox
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 12
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: FSM CSV task import (AR_LOCKBOX.csv, Status I); read back by export compare (business unit and receipt source masked)
depends_on: an existing automatic receipt source in the business unit (AR_MANAGE_RECEIPT_SOURCES, read only)
test_records: lockboxes GAPFILL_AB_AR11_LB2, GAPFILL_AB_AR11_LB3F (inactive); LB1 refused, not created
notes: Oracle requires BankOriginationNumber, RequireBillingLocationFlag, the set (SetCode COMMON accepted) and the receipt source (BatchSourceName). Receipt method, bank account and matching rules left empty (accepted). ProcessIds 100004743595186 (refused), 100004743592959 (own), 100004744564461 (F).
