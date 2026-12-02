task_code: ORA_RCS_MANAGE_SCM_COMMON_LOOKUPS
task_name: Manage SCM Common Lookups
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (F passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: none
test_records: FSCRT_HF_GF_SLK1, FSCRT_HF_GF_SLK1F
notes: Own test ProcessId 100004743515700; fresh tests 100004744471262 (F). Read back by export compare (existing changed 0) and REST: standardLookups/<type>/child/lookupCodes (count 1). Minutes are batch shares (tasks run in parallel).
