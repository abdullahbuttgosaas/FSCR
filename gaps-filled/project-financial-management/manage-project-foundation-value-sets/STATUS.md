task_code: ORA_PJF_MANAGE_VALUE_SETS
task_name: Manage Project Foundation Value Sets
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 5
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS v1.0.0; wording fixed; fresh R PASS v1.0.2, no wrong sentence)
route: FSM CSV (FND_APP_FLEX_VALUE_SET + ORA_FND_APP_FLEX_VALUE_SET_VALUE), ModuleId read by REST standardLookups; read-back by second export and REST valueSets
depends_on: none (needs the scope module's ModuleId, read live)
test_records: FSCRT_AA_GF_PFV1 (100004744500826, own test); FSCRT_AA_GF_PFVF (100004743558658, fresh F (v1.0.0)); FSCRT_AA_GF_PFV2R (100004743552582, re-test R (v1.0.2))
notes: PFM batch 09 (sitting 5, AA). Own test: 3 rows processed, 0 failed, IMPORT PASS; read-back PASS (export compare: value set +1, values +2, removed 0, changed 0, ModuleId matches; REST valueSets count 1 with 2 values). ModuleId read live from the 104 lookup types matching PJF_%. Fresh F PASS on v1.0.0; testers reported wording faults in the shared template, fixed in v1.0.1 and v1.0.2; fresh R PFV2R on v1.0.2 PASS, no wrong sentence (PJF waited for the PJT test: same export scope). Own read-back of all records in a new export: all present with 2 values each.
