task_code: ORA_AR_MANAGE_CREDIT_CASE_FOLDER_TEMPLATES
task_name: Manage Credit Case Folder Templates
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-12-03
minutes_to_write: 8
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_CFF, first run)
route: FSM CSV task import (template + 288 detail rows), copy of a seeded template
depends_on: a seeded template to copy
test_records: FSCRT_AM_GF_CF1, FSCRT_AM_GF_CFF
notes: Created disabled and not default.
