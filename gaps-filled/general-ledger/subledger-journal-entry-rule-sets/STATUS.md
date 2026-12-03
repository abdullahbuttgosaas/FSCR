task_code: XLA_MANAGE_SUBLEDGER_JOURNAL_ENTRY_RULE_SET
task_name: Manage Subledger Journal Entry Rule Sets
module: General Ledger
status: tested
filled_by: SS
date: 02/12/2026
minutes_to_write: 20
minutes_to_test: 10
waiting_minutes: 15
fresh_claude_pass: yes (JE1F pass, read back after the stop)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing rule set to copy
test_records: FSCRT_SS_GF_JE1 (4503502), FSCRT_SS_GF_JE1F (status read from log; compare PASS)
notes: JE1F import completed before the stop; read back on 02/12 with the skill's own compare (5 rows, 0 existing changed). Minutes approximate.
