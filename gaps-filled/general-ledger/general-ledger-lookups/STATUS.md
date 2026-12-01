task_code: GL_MANAGE_GENERAL_LEDGER_LOOKUPS
task_name: Manage General Ledger Lookup Values
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 12
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (LT1F pass, no wrong sentence)
route: REST POST standardLookups and child lookupCodes (GL module id read live)
depends_on: none
test_records: FSCRT_SS_GF_LT1 / FSCRT_SS_GF_C1, FSCRT_SS_GF_LT1F / FSCRT_SS_GF_C1F
notes: New own lookup type used instead of adding codes to Oracle's GL types. Task FSM export lists the new type (ModuleKey GL). Minutes approximate.
