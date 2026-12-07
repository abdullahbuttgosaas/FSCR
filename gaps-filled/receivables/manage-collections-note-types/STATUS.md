task_code: IEX_MANAGE_COLLECTIONS_NOTE_TYPE
task_name: Manage Collections Note Type
module: Receivables
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes
route: FSM CSV (standard lookup package, type ZMM_NOTE_TYPE) + REST read-back
depends_on: none (seeded type ZMM_NOTE_TYPE)
test_records: own GAPFILL_AB_AR7_CNT1 (ProcessId 100004743592195); fresh GAPFILL_AB_AR7_CNT2F (ProcessId 100004744559897)
notes: Batch 07 (AB sitting 4, prefix GAPFILL_AB_). Tested by a fresh Claude (Sonnet) on the test environment, record created and read back. Minutes are estimates (batch shares); sign-in not counted.
