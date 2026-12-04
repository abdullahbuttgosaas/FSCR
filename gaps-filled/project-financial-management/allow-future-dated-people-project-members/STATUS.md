task_code: PJF_ALLOW_FUTUREDATED_PEOPLE_PROJECT_MEMBERS_PROFILE_OPT
task_name: Allow People with Future Effective Start Dates as Project Members
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence)
route: FSM CSV (FND profile package: option row from REST + one SITE value row), test-and-restore; REST profileOptions read-back
depends_on: profile option PJF_ALLOW_FDE_AS_PM with a SITE value (Y); SITE level enabled and updatable
test_records: no new record: SITE value of PJF_ALLOW_FDE_AS_PM changed Y -> N and restored (ProcessIds 100004744546544 / 100004744546559); fresh test: F v1.0.0 100004744547282/not reported; R v1.0.1 100004744546879/100004744546940; R2 v1.0.2 100004743577075/100004743578082
notes: Batch 21. own test-and-restore: change Y -> N ProcessId 100004744546544, restore ProcessId 100004744546559, REST proves both. Fresh: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence). Wording fixed after fresh rounds F and R, so a second and a third fresh round were run. Tester suggestions not applied: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
