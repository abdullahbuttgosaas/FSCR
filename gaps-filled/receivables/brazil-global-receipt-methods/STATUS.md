task_code: ORA_JL_MANAGE_GLOBAL_RECEIPT_MEHOTDS_FOR_BRAZIL
task_name: Manage Global Receipt Methods for Brazil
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
notes: Not tested: the row extends a receipt method on a Brazilian bank account. None exists (all banks were US; own test bank GAPFILL_AB_AR16_BRBK1 has no branch or account). On a real receipt method it would change its collections. Next: own Brazilian branch + bank account + receipt class + receipt method, then one row.
