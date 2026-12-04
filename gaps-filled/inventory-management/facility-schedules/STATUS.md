task_code: ORA_RCS_SEARCH_FACILITY_SCHEDULES
task_name: Search Facility Schedules
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 2026-12-04
minutes_to_write: 6
minutes_to_test: 9
waiting_minutes: 7
fresh_claude_pass: yes (F, R passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: an existing TIME workday pattern (referenced)
test_records: FSCRT_HF_GF_SCH1; FSCRT_HF_GF_SCH1F; FSCRT_HF_GF_SCH1R
notes: Own test ProcessId 100004743574005; fresh tests F 100004743571767, R 100004743574196. Read back by export compare (existing changed 0); and REST (schedules, count 1). Minutes are batch shares (tasks ran in parallel).
