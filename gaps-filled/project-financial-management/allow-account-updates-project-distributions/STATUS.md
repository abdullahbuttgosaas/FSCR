task_code: PJC_ALLOW_UPDATE_OF_ACCTS_PROJECT_DISTRIBUTIONS_PROFILE_OPT
task_name: Allow Account Updates on Project-Related Distributions
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence)
route: FSM CSV (FND profile package: option row from REST + one USER value row); REST userProfileOptionValues read-back
depends_on: profile option PJC_ALLOW_ACCOUNT_OVERRIDE with USER level enabled and updatable; an own test user with no roles (SCIM id as LevelValue)
test_records: USER value Y for GAPFILL_AB_B11_U1 (ProcessId 100004744549325); fresh test: USER GAPFILL_AB_B11_U2F = Y (F, v1.0.0, ProcessId 100004744546766); U3R = N (R, v1.0.1, 100004744547361); U4R = Y (R2, v1.0.2, 100004743577027)
notes: Batch 21. own test: USER value Y for GAPFILL_AB_B11_U1, ProcessId 100004744549325. Fresh: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence). Wording fixed after fresh rounds F and R, so a second and a third fresh round were run. Tester suggestions not applied: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
