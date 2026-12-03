task_code: XLA_MANAGE_SUBLEDGER_APPLICATION
task_name: Manage Subledger Application
module: General Ledger
status: tested
filled_by: SS
date: 03/12/2026
minutes_to_write: 12
minutes_to_test: 10
waiting_minutes: 16
fresh_claude_pass: yes on second fresh run (FSCRT_SS_GF_SA4F, ProcessId 4509908, compare PASS); first fresh run SA3F refused because the brief gave a journal source already used (4509867, nothing created)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: an existing custom application as template; one NEW unused journal source per application (journal-sources skill)
test_records: FSCRT_SS_GF_SA2 (ProcessId 4509773); FSCRT_SS_GF_SA4F (4509908) with journal source FSCRT_SS_GF_JS2F (4509890)
notes: New custom subledger application (Manual and Third-Party Merge classes, 32 rows in 15 files). JeSourceKey must be an existing journal source used by no other application (XLA_AB_JESOURCE_NOT_UNIQUE otherwise); the application creates no journal source. Normal event classes need a transaction view (see transaction-objects card).
