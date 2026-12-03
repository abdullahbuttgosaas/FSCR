task_code: ORA_VRM_MANAGE_CONTRACT_IDENTIFICATION_RULES
task_name: Manage Contract Identification Rules
module: Revenue Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 8
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (F PASS, no wrong sentence)
route: FSM CSV
depends_on: none
test_records: own GAPFILL_AB_RV4_CR1 (try 1 ProcessId 100004744535703 refused: empty ContractRuleId; try 2 ProcessId 100004744535770 PASS); fresh GAPFILL_AB_RV4_CR2F (ProcessId 100004744532892)
notes: Batch 04. Cause of try 1: Oracle refuses an EMPTY id column (For input string ""); any whole number works, Oracle stores its own id. Rule detail rows not covered. Minutes are estimates.
