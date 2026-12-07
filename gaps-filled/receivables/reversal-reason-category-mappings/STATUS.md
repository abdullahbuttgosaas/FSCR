task_code: ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING
task_name: Manage Receivables Reversal Reason to Category Mappings
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 9
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (F passed first try; a ZIP check note was added after, no re-test needed)
route: FSM CSV task import (ORA_AR_REVERSAL_REASONS.csv: ReversalReasonCode, ReversalCategory, PaymentStandard, EnableFlag)
depends_on: none for a test (own reason code; category NSF and standard ISO20022 are fixed values)
test_records: GAPFILL_AB_AR9_RR1, GAPFILL_AB_AR9_RR2F (NSF, ISO20022, EnableFlag N)
notes: Export empty before the first load. The import did not check the reason code against a lookup (own code accepted); the reversal lookups are not visible by REST standardLookups, and Oracle's guide page was not reachable, so the meaning of the task and other category/standard values are GUESS. ProcessIds 100004744564069 (own), 100004743594800 (fresh F).
