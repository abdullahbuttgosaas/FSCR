task_code: PJT_MANAGE_MILESTONES
task_name: Manage Milestones
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, wording fixed, fresh R PASS)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE), type row copied unchanged from REST, new code row; read-back by REST and second export
depends_on: lookup type PJT_REQMT_MILESTONE (exists, extensible)
test_records: GAPFILL_AB_PF17_MS1 (ProcessId 100004743575323); GAPFILL_AB_PF17_MSF (100004744543079, fresh F); GAPFILL_AB_PF17_MSR (100004744542851, fresh R)
notes: Batch 17. Same recipe as the other standard-lookup tasks of this module. Export empty before (0 rows), REST showed 0 codes. Fresh test: F found a wrong PASS line (added 1 on both files; real: code file 1, type file 0) and a DESC placeholder without example: fixed, R passed. Suggestion not applied: 'expect codes = before + 1'.
