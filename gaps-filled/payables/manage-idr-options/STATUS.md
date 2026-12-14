task_code: ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS
task_name: Manage Intelligent Document Recognition Options
module: Payables
status: written
filled_by: AK
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: no (not run: unsafe to test)
route: FSM setup CSV import, ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS.csv (one global row) + ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTION_EXTENSIONS.csv; no REST resource found
depends_on: approval of the environment owner to create the global IDR options row (absent here)
test_records: none created (3 refused extension tries; export after 0 rows)
notes: unsafe to test: the options row is one global record with no name; it is absent here (export 0 rows), so creating it replaces the IDR defaults for every business unit and cannot be removed by import (old state "absent" cannot be put back; test-and-restore impossible). The safe way (a new disabled extension row FSCRT_AK_GF_IDR1 / _I3) is refused by Oracle in 3 tries: JBO-27041 "Value <19-digit number> for field ExtensionOptionId exceeds the number of decimal places allowed" (key derived from the row; who-columns no help; nothing created). Safe when: a private environment, the owner approves the options row, or an environment where it exists (test-and-restore of one flag).
