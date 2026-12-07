task_code: ORA_JL_MANAGE_COLLECTIONS_REMITTANCE_BATCH_TEMPLATES_FOR_BRAZIL
task_name: Manage Collections Remittance Batch Templates for Brazil
module: Receivables
status: written
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 7
minutes_to_test: 0
waiting_minutes: 4
fresh_claude_pass: n/a (not tested)
route: FSM CSV task import (export verified, import GUESS)
depends_on: Brazilian bank account and receipt method
test_records: none (not loaded)
notes: Not tested: a template names a Brazilian receipt method and bank account; none exist here (see brazil-global-receipt-methods). A new PREFIX template is safe once that chain exists. Next: build the chain, then one template + one bank account row.
