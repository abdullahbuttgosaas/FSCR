task_code: ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS
task_name: Manage Virtual Card Programs
module: Payables
status: tested
filled_by: AK
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (fresh F passed first try, no wrong sentence)
route: FSM setup CSV import, ORA_IBY_FINANCING_PROGRAM.csv (header; usage CSV not loaded); no REST resource found
depends_on: an existing bank (REST cashBanks); lookup codes ORA_IBY_VCARD_ISSUER_TYPE and ORA_IBY_VCARD_TYPE read live
test_records: FSCRT_AK_GF_VC1; FSCRT_AK_GF_VC1F
notes: header only (a program without a usage/card row is not used by any payment); BankName and HomeCountry come back empty in the export although sent; usage rows need a payment card (not tested)
