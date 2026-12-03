task_code: IBY_MANAGE_CODE_MAP_GROUPS
task_name: Manage Code Map Groups
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F passed first try, no wrong sentence reported)
route: FSM setup CSV import, IBY_CODE_MAP_GROUP.csv + ORA_IBY_CODE_MAP_FIELD.csv + ORA_IBY_CODE_MAP_FIELD_VALUE.csv in one package; no REST resource
depends_on: -
test_records: FSCRT_AK_GF_CM1; FSCRT_AK_GF_CM1F
notes: stand-alone; group + field + value in one package; log counts only the group, the export compare proves field, value and translation
