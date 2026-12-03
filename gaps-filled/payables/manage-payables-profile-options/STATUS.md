task_code: AP_MANAGE_PAYABLES_PROFILE_OPTIONS
task_name: Manage Payables Profile Options
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F passed first try, no wrong sentence reported)
route: FSM setup CSV import, FND_APP_PROFILE_OPTION.csv + ORA_FND_APP_PROFILE_OPTION_LEVEL.csv + FND_APP_PROFILE_VALUE.csv in one package; REST genericLookups (ModuleId) + profileOptions (read-back)
depends_on: Payables ModuleId read live by REST genericLookups
test_records: FSCRT_AK_GF_PO1; FSCRT_AK_GF_PO1F
notes: new PREFIX profile option with a SITE value (Oracle adds PRODUCT and USER levels, disabled); no existing option or value changed
