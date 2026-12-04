task_code: PJC_DEF_EXPENDITURE_ITEM_DATE_FOR_SUPPLIER_CST_PROFILE_OPT
task_name: Specify Default Expenditure Item Date for Supplier Cost Transactions
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence)
route: FSM CSV (FND profile package: option row from REST + one SITE value row), test-and-restore; REST profileOptions read-back
depends_on: profile option PJC_DEFAULT_EI_DATE with a SITE value (POTRNSDT); SITE level enabled and updatable
test_records: no new record: SITE value of PJC_DEFAULT_EI_DATE changed POTRNSDT -> INVTRNSDT and restored (ProcessIds 100004744543541 / 100004744543581); fresh test: F v1.0.0 100004744546743/100004744546807; R v1.0.1 100004744543758/100004744543802; R2 v1.0.2 100004743578042/100004744543903
notes: Batch 22. own test-and-restore: change POTRNSDT -> INVTRNSDT ProcessId 100004744543541, restore ProcessId 100004744543581, REST proves both. Fresh: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence). Wording fixed after fresh rounds F and R, so a second and a third fresh round were run. Tester suggestions not applied: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
