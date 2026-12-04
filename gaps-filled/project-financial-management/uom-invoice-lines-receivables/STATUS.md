task_code: PJB_UOM_USE_PJT_INVOICE_LINES_RECEIVABLES_PROFILE_OPT
task_name: Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 9
fresh_claude_pass: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence)
route: FSM CSV (FND profile package: option row from REST + one SITE value row), test-and-restore; REST profileOptions read-back
depends_on: profile option PJB_AR_INVOICE_UOM with a SITE value (EA); SITE level enabled and updatable
test_records: no new record: SITE value of PJB_AR_INVOICE_UOM changed EA -> BX and restored (ProcessIds 100004744549495 / 100004744547224); fresh test: F v1.0.0 100004743576335/100004744543708; R v1.0.1 100004744549860/100004744543820; R2 v1.0.2 100004743577093/100004743576923
notes: Batch 22. own test-and-restore: change EA -> BX ProcessId 100004744549495, restore ProcessId 100004744547224, REST proves both. Fresh: yes (3 rounds F, R, R2; R2 on v1.0.2 found no wrong sentence). Wording fixed after fresh rounds F and R, so a second and a third fresh round were run. Tester suggestions not applied: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
