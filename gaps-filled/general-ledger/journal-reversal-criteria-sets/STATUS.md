task_code: GL_MANAGE_JOURNAL_REVERSAL_CRITERIA_SETS
task_name: Manage Journal Reversal Criteria Sets
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 12
minutes_to_test: 10
waiting_minutes: 16
fresh_claude_pass: yes (RV1F pass; fixes; RV1R pass; ordering fix; RV2R pass)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: GL_MANAGE_JOURNAL_CATEGORIES (the line's category must exist)
test_records: FSCRT_SS_GF_RV1 (4489747), RV1F (4489799), RV1R (4489833), RV2R (4489862)
notes: Oracle fills one default line per journal category; reversal period/date codes other than NO_DEFAULT were refused in the module test. Minutes approximate, from the batch time log.
