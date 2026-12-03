task_code: IBY_MANAGE_FORMATS
task_name: Manage Formats
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 7
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: yes (fresh F passed; template-row and uniqueness wording fixed; retest R passed with no wrong sentence)
route: FSM setup CSV import, IBY_FORMAT.csv (US translation automatic); no REST resource
depends_on: an existing BI Publisher template of the format type (read only)
test_records: FSCRT_AK_GF_FM1; FSCRT_AK_GF_FM1F; FSCRT_AK_GF_FM1R
notes: stand-alone format reusing a seeded BI Publisher template; validations and code map group columns still GUESS
