task_code: ORA_FLA_MANAGE_TRANS_DFF
task_name: Manage Lease Accounting Transaction Descriptive Flexfield
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 5
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (CX3F pass, no wrong sentence)
route: FSM CSV (descriptive flexfield package: new disabled context + one segment), export compare and REST deployment status
depends_on: a deployed lease transaction flexfield (FLA_LEASE_OBLIGATIONS_DFF) and a text value set
test_records: contexts GAPFILL_AB_F2_CX3, GAPFILL_AB_F2_CX3F (disabled) on FLA_LEASE_OBLIGATIONS_DFF
notes: lease tables refuse ATTRIBUTE15 (FND-2637); ATTRIBUTE_CHAR1 works
