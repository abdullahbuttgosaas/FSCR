task_code: ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS
task_name: Manage Project Type Cost Exclusions
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 9
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: yes (F v1.0.0 PASS; v1.0.1 R PASS with a broken command; v1.0.2 R2 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: an own project type (PJF_MANAGE_PROJECT_TYPES, FSM CSV; commands in the skill)
test_records: GAPFILL_AB_CM4_PT1 (own test, type 100004743560358, row 100004744527009); GAPFILL_AB_CM4_PT2F (fresh F v1.0.0, 100004743560430 / 100004744526571); GAPFILL_AB_CM4_PT3R (R v1.0.1, 100004743560489 / 100004744525600); GAPFILL_AB_CM4_PT4R (R2 v1.0.2, 100004744527347 / 100004744526625)
notes: Cost Management batch 04 (sitting 2). Prerequisite made with PREFIX names by CSV (FSCR's own manage-project-types task). F PASS but had to work out the project type commands: v1.0.1 gives them. R found literal 
 in two commands (broken line breaks): v1.0.2 fixed; R2 PASS pasting the commands as written. Compares PASS (own: exclusions 0 -> 1; F: 1 -> 2; R: 2 -> 3; R2: 3 -> 4; existing changed 0). no REST read-back for the exclusion row (projectTypesLOV reads the prerequisite project type). Minutes are batch shares.
