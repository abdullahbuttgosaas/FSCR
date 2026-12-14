task_code: AP_MANAGE_REPORTING_ENTITIES
task_name: Manage Reporting Entities
module: Payables
status: tested
filled_by: AK
date: 2026-12-07
minutes_to_write: 7
minutes_to_test: 6
waiting_minutes: 3
fresh_claude_pass: yes (fresh F passed first try, no wrong sentence)
route: FSM setup CSV import, AP_REPORTING_ENTITY.csv + AP_REPORTING_ENTITY_LINE.csv (key BU + location); no REST resource
depends_on: a business unit with a primary ledger (REST finBusinessUnitsLOV, ledgersLOV); an active US location (REST hcmRestApi locations); a balancing segment value (REST accountCombinationsLOV)
test_records: FSCRT_AK_GF_RE1; FSCRT_AK_GF_RE1F
notes: the CSV key is BU + location code, so a new entity must use a pair not in the export (else it updates that entity); the line rows carry no name (builder/compare --prefix-exempt AP_REPORTING_ENTITY_LINE.csv)
