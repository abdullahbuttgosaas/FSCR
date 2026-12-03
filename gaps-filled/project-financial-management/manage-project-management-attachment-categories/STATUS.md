task_code: ORA_PJT_MANAGE_APPLICATIONS_CORE_ATTACHMENT_CATEGORIES
task_name: Manage Project Management Attachment Categories
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 9
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS v1.0.0; wording fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (FND_APP_ATTACHMENT_CATEGORY + ORA_FND_APP_ATTACHMENT_CATEGORY), ModuleId read by REST standardLookups (module PJT); read-back by second export
depends_on: none (needs the PJT module's ModuleId, read live)
test_records: FSCRT_AA_GF_PTA1 (100004743531347, own test); FSCRT_AA_GF_PTAF (100004744490306, fresh F (v1.0.0)); FSCRT_AA_GF_PTAR (100004744490442, re-test R (v1.0.1))
notes: PFM batch 08 (sitting 4, AA). Own test: Total Objects Failed 0 (read_import_log prints a false FAIL: second '0 rows' line); export compare READBACK PASS (added 1, removed 0, changed 0; ModuleId = PJT module, read live from the 62 PJT lookup types). Fresh F PASS on v1.0.0; testers reported 2 wrong sentences (Step 4 log order and exit code 1 not mentioned; Step 1 said both CSVs list earlier categories, the entity CSV stays 0): fixed in v1.0.1; fresh R PASS on v1.0.1 with no wrong sentence. Own read-back of own, F and R records in a new export: all present.
