task_code: IBY_MANAGE_TRANSMISSION_CONFIGURATIONS
task_name: Manage Transmission Configurations
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F passed first try, no wrong sentence reported)
route: FSM setup CSV import, IBY_TRANSMISSION_CONFIGURATION.csv + ORA_IBY_PAYMENT_SYSTEM_TRAN_VAL.csv with the seeded protocol row copied unchanged; no REST resource
depends_on: a seeded transmission protocol (e.g. FILE_PULL, read only)
test_records: FSCRT_AK_GF_TC1; FSCRT_AK_GF_TC1F
notes: hierarchical: seeded protocol row copied unchanged (compare shows protocol and parameters changed 0); log counts only the protocol
