task_code: GL_MANAGE_ACCOUNTING_AND_REPORTING_SEQUENCES
task_name: Manage Accounting and Reporting Sequences
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 10
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (SQ1F pass; its one 'wrong' claim checked and false: inspect_export.py hides user-name values)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: none
test_records: FSCRT_SS_GF_SQ1 / SQ1_V1 (4502912), FSCRT_SS_GF_SQ1F / SQ1F_V1 (4502923)
notes: Header + version only; no ledger assignment (would change a shared ledger's numbering). GaplessFlag stored as G when N or nothing is sent. Minutes approximate.
