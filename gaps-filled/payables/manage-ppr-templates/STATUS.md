task_code: ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE
task_name: Create Payment Process Request Templates
module: Payables
status: tested
filled_by: AK
date: 2026-12-07
minutes_to_write: 5
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (fresh F passed first try, no wrong sentence)
route: FSM setup CSV import, ORA_PAYMENT_PROCESS_REQUEST_TEMPLATES.csv (+5 selection-group CSVs, empty when all options are ALL); no REST resource (404)
depends_on: -
test_records: FSCRT_AK_GF_PPR1; FSCRT_AK_GF_PPR1F
notes: minimal template (all selection options ALL, no bank account, supplier or approver) needs no other record; several columns hold display values (copy from an existing row)
