task_code: WSH_MANAGE_TRANSPORTATION_SCHEDULES
task_name: Manage Transportation Schedules
module: Inventory Management
status: tested
filled_by: HF (Claude, Opus)
date: 01/12/2026
minutes_to_write: 12
minutes_to_test: 18
waiting_minutes: 14
fresh_claude_pass: yes (F and R and R2 and R3 passed; the last run reported no wrong sentence)
route: FSM CSV (task-level export and import)
depends_on: WSH_MANAGE_CARRIERS (own test carrier created by FSM CSV); an existing schedule (referenced)
test_records: assignments for carriers FSCRT_HF_GF_CAR1, FSCRT_HF_GF_CAR1F, FSCRT_HF_GF_CAR1R, FSCRT_HF_GF_CAR2R, FSCRT_HF_GF_CAR3R (each carrier created as prerequisite)
notes: Own test ProcessId 100004743519680; fresh tests 100004744479385 (F), 100004744479786 (R), 100004743524214 (R2), 100004743526691 (R3). Read back by export compare (existing changed 0) and REST: none for assignments (carrier prerequisite read by REST carriers / hubOrganizations). Minutes are batch shares (tasks run in parallel).
