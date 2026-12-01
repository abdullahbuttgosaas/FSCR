task_code: XLA_MANAGE_SUBLEDGER_ACCOUNTING_LOOKUPS
task_name: Manage Subledger Accounting Lookups
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 5
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (XL1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), rows written in full
depends_on: none
test_records: FSCRT_SS_GF_XL1/XC1 (4503351), FSCRT_SS_GF_XL1F/XC1F (4503397)
notes: Built by a builder agent. ViewApplicationId 602, ModuleKey FinXlaSharedObj (LBA), module id from the export; REST lookup resources do not show these types, the task export does (compare PASS). Codes disabled. Minutes approximate.
