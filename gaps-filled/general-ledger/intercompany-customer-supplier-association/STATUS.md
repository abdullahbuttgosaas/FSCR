task_code: FUN_MANAGE_INTERCOMPANY_CUSTOMER_SUPPLIER_ASSOCIATION
task_name: Manage Intercompany Customer Supplier Association
module: General Ledger
status: written
filled_by: SS
date: 01/12/2026
minutes_to_write: 10
minutes_to_test: 0
waiting_minutes: 4
fresh_claude_pass: no
route: FSM CSV import (not loaded)
depends_on: a legal entity, its supplier and customer account
test_records: none
notes: Unsafe to test: the association is keyed by legal entity; every legal entity on the shared environment belongs to someone's setup, and adding or replacing its supplier/customer changes how its intercompany invoices are created; no CSV removal. Safe way checked: a test intercompany organization (FSCRT_SS_GF_IO1) does not help because the key is the legal entity. Would be safe with a test-owned legal entity plus test supplier and customer account.
