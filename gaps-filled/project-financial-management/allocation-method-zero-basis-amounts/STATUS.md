task_code: PJC_PROJECT_ALLOCATION_METHOD_BASIS_AMOUNT_ZERO_PROFILE_OPT
task_name: Specify Allocation Method for Zero-Basis Amounts
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence)
route: FSM CSV (FND profile package: option row from REST + one SITE value row), test-and-restore; REST profileOptions read-back
depends_on: profile option PJC_ALLOC_METH_BASIS_ZERO with a SITE value (ERROR); SITE level enabled and updatable
test_records: no new record: SITE value of PJC_ALLOC_METH_BASIS_ZERO changed ERROR -> SPREAD_EVENLY and restored (ProcessIds 100004744548969 / 100004744549000); fresh test: F v1.0.0 100004744546677/100004744547312; R v1.0.1 100004744546909/100004744546985; R2 v1.0.2 100004744543878/100004743578132
notes: Batch 21. own test-and-restore: change ERROR -> SPREAD_EVENLY ProcessId 100004744548969, restore ProcessId 100004744549000, REST proves both. Fresh: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence). Wording fixed after fresh rounds F and R, so a second and a third fresh round were run. Tester suggestions not applied: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
