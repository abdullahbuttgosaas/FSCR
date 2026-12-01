task_code: FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES
task_name: Manage Intercompany Transaction Types
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 10
minutes_to_test: 10
waiting_minutes: 14
fresh_claude_pass: yes (IT1F failed on the 16-character code: skill error, fixed to max 15; ITR pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: a conversion rate type (seeded Corporate)
test_records: FSCRT_SS_GF_IT1 (4489804), FSCRT_SS_GF_IT1F refused (4489832, JBO-27040, nothing created), FSCRT_SS_GF_ITR (4489864)
notes: TrxTypeCode max 15 characters (VERIFIED). Test types disabled. Minutes approximate.
