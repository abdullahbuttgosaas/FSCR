task_code: ORA_XLA_MANAGE_FORMULA
task_name: Manage User-Defined Formulas
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (FO1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), round trip of a working formula
depends_on: an existing formula to copy (application, entity, event class, source)
test_records: FSCRT_SS_GF_FO1 (4503429), FSCRT_SS_GF_FO1F (4503469)
notes: Built by a builder agent. Oracle stores the formula enabled even when sent disabled; not used by any rule. Minutes approximate.
