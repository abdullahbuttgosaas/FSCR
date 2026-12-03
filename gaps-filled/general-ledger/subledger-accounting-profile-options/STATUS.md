task_code: XLA_MANAGE_SUBLEDGER_ACCOUNTING_PROFILE_OPTIONS
task_name: Manage Subledger Accounting Profile Options
module: General Ledger
status: tested
filled_by: SS
date: 03/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (FSCRT_SS_GF_XP2F, ProcessId 4509796, compare PASS)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: Subledger Accounting ModuleId from an Oracle option row of the export
test_records: FSCRT_SS_GF_XP1 (ProcessId 4509766); FSCRT_SS_GF_XP2F (4509796)
notes: New profile option definition in application 602 only; no value row. REST profileValues does not read options back.
