task_code: PJF_NUMBER_DAYS_AFTER_TERMINATION_DISP_EMP_PJTS_PROFILE_OPT
task_name: Specify Number of Days to Display People with Terminated Assignments
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence)
route: FSM CSV (FND profile package: option row from REST + one SITE value row), test-and-restore; REST profileOptions read-back
depends_on: profile option PJF_TERMINATED_EMPLOYEE_DAYS with a SITE value (0); SITE level enabled and updatable
test_records: no new record: SITE value of PJF_TERMINATED_EMPLOYEE_DAYS changed 0 -> 1 and restored (ProcessIds 100004743576133 / 100004744543622); fresh test: F v1.0.0 100004744547297/100004743576355; R v1.0.1 100004743576639/100004743576708; R2 v1.0.2 100004743576881/100004744543933
notes: Batch 22. own test-and-restore: change 0 -> 1 ProcessId 100004743576133, restore ProcessId 100004744543622, REST proves both. Fresh: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence). Wording fixed after fresh rounds F and R, so a second and a third fresh round were run. Tester suggestions not applied: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
