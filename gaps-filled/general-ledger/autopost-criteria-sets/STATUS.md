task_code: GL_MANAGE_AUTOMATIC_POSTING_CRITERIA_SETS
task_name: Manage AutoPost Criteria Sets
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 10
minutes_to_test: 10
waiting_minutes: 16
fresh_claude_pass: yes (AP1F pass; fixes; AP1R pass; ordering fix; AP2R pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: none with ALL; named ledger/source/category/period must exist
test_records: FSCRT_SS_GF_AP1 (4489748), AP1F (4489795), AP1R (4489830), AP2R (4489863)
notes: All test sets are disabled (EnabledFlag N). Minutes approximate, from the batch time log.
