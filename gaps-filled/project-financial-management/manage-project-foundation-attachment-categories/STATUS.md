task_code: ORA_PJF_MANAGE_ATTACHMENT_CATEGORIES
task_name: Manage Project Foundation Attachment Categories
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-01
minutes_to_write: 6
minutes_to_test: 12
waiting_minutes: 10
fresh_claude_pass: yes (fresh F PASS v1.0.0; wording fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (FND_APP_ATTACHMENT_CATEGORY + ORA_FND_APP_ATTACHMENT_CATEGORY), ModuleId read by REST standardLookups (module PJF); read-back by second export
depends_on: none (needs the PJF module's ModuleId, read live)
test_records: FSCRT_AA_GF_PFA1 (100004744490045, own try 1, ModuleId empty: log 0 failed but nothing created, proven absent by two exports); FSCRT_AA_GF_PFA2 (100004744489075, own test); FSCRT_AA_GF_PFAF (100004743530535, fresh F (v1.0.0)); FSCRT_AA_GF_PFAR (100004744490476, re-test R (v1.0.1))
notes: PFM batch 07 (sitting 4, AA). Own test: Total Objects Failed 0 (read_import_log prints a false FAIL: second '0 rows' line); export compare READBACK PASS (added 1, removed 0, changed 0; ModuleId = PJF module, read live from the 104 PJF lookup types). Try 1 without ModuleId created nothing (cause proven: the category is stored only with the module's ModuleId); try 2 with ModuleId passed. Fresh F PASS on v1.0.0; testers reported 2 wrong sentences (Step 4 log order and exit code 1 not mentioned; Step 1 said both CSVs list earlier categories, the entity CSV stays 0): fixed in v1.0.1; fresh R PASS on v1.0.1 with no wrong sentence. Own read-back of own, F and R records in a new export: all present.
