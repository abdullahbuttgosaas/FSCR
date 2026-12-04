task_code: PJC_DERIVE_BILLABLE_STATUS_OF_EXPENDITURE_ITEMS_FROM_WORK_TYPE
task_name: Derive Billable Status of Expenditure Items from Work Type
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence)
route: FSM CSV (FND profile package: option row from REST + one SITE value row), test-and-restore; REST profileOptions read-back
depends_on: profile option PJC_DERIVE_BILL_WORK_TYPE with a SITE value (N); SITE level enabled and updatable
test_records: no new record: SITE value of PJC_DERIVE_BILL_WORK_TYPE changed N -> Y and restored (ProcessIds 100004744547206 / 100004743576158); fresh test: F v1.0.0 100004744543667/100004744549805; R v1.0.1 100004744549842/100004744546970; R2 v1.0.2 100004744543863/100004743578117
notes: Batch 22. own test-and-restore: change N -> Y ProcessId 100004744547206, restore ProcessId 100004743576158, REST proves both. Fresh: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence). Wording fixed after fresh rounds F and R, so a second and a third fresh round were run. Tester suggestions not applied: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
