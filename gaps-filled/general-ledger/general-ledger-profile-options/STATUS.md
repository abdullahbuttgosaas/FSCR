task_code: GL_MANAGE_GENERAL_LEDGER_PROFILE_OPTIONS
task_name: Manage General Ledger Profile Options
module: General Ledger
status: tested
filled_by: SS
date: 03/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (FSCRT_SS_GF_PO2F, ProcessId 4509798, compare PASS)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: General Ledger ModuleId from an Oracle option row of the export
test_records: FSCRT_SS_GF_PO1 (ProcessId 4509747); FSCRT_SS_GF_PO2F (4509798)
notes: New profile option definition only (1 option + 3 level rows, only SITE enabled); no value set on any option. REST profileValues cannot read definitions back (count 0 even for options with values): the compare is the proof.
