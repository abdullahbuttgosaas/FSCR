task_code: XLA_MANAGE_ACCOUNTING_CLASS_USAGES
task_name: Manage Accounting Class Usages
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 15
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (CU3F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: a ledger name for the disabled assignment definition
test_records: FSCRT_SS_GF_CU1 (4504075, 0 rows), FSCRT_SS_GF_CU2 (4504094), FSCRT_SS_GF_CU3F (4507114)
notes: Children load only with their parent class usage in the same ZIP; Succeeded can mean 0 rows, so the read-back is required. Minutes approximate.
