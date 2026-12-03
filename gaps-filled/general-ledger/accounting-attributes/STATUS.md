task_code: XLA_MANAGE_ACCOUNTING_ATTRIBUTES
task_name: Manage Accounting Attributes
module: General Ledger
status: failed
filled_by: SS
date: 03/12/2026
minutes_to_write: 8
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: no (nothing loaded)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: own custom subledger application with a normal event class (needs a transaction view)
test_records: none created (tries 4509816, 4509836 refused)
notes: Try 1 event class MANUAL and try 2 THIRD_PARTY_MERGE refused XLA_AAA_INVALID_APP_ECC; a normal event class needs a transaction view (XLA_AB_INVALID_TRX_VIEW_NAME). Next step: an Oracle-documented transaction view for custom applications.
